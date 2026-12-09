
import pytest
import pathlib
import re
import base64
import pytest_html
from pathlib import Path



from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

@pytest.fixture(scope='function') 
def navegador():
    service = Service(ChromeDriverManager().install())
    navegador = webdriver.Chrome(service=service)

    yield navegador 
    navegador.quit()
    #yield lo abre al anvegador durante la prueba y con quit se cierra despues
    # considerar el scope, quiero que quede siempre abierto el navegador hasta que terminen las pruebas?
    # le iba a agregar el scope=module para que no se cierre nunca,
    # pero quiza quedaba en un estado por el anterior test que no me dejaba hacer el actual
    # lo deje predeterminado en function

#Para ingresar a mi navegador
@pytest.fixture
def usuario_login(navegador):

    navegador.get("https://www.saucedemo.com/")

    espera = WebDriverWait(navegador, 10)

    espera.until(
        EC.visibility_of_element_located((By.ID, "user-name"))
    ).send_keys("standard_user")

    navegador.find_element(By.ID, "password").send_keys("secret_sauce")

    navegador.find_element(By.ID, "login-button").click()

    espera.until(EC.visibility_of_element_located((By.CLASS_NAME, "inventory_item")))

    return navegador


# esto es hook:
def pytest_html_report_title(report):
    report.title = "Reporte de Automatizacion - Proyecto: Sauce Demo"


#CAPTURA DEL ERROR CADA VEZ QUE HAY FAILED TEST:
# hookwrapper=True permite interceptar el resultado una vez que Pytest termina de ejecutar cada fase.
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    # Esperamos a que Pytest genere el reporte
    outcome = yield

    # Tomo el resultado de la ejecucion
    reporte = outcome.get_result()

    # Se comprueba que se ejecutie SI el test fallo
    if reporte.when == "call" and reporte.failed:

        # Llamo al navegador Selenium desde el fixture
        navegador = item.funcargs.get("navegador")

        if navegador:

            # Creamos la carpeta de las screenshots
            carpeta = Path("reports/screenshots")
            carpeta.mkdir(parents=True, exist_ok=True)

            # nombre del archivo de imagen, tomaria las carpetas y archivos para armarle un nombre
            nombre = re.sub(
                r"[^a-zA-Z0-9_-]",
                "_",
                item.nodeid
            )

            # Este es la ruta y el nombre de la captura
            ruta_captura = carpeta / f"{nombre}.png"

            # Selenium toma la captura de pantalla
            navegador.save_screenshot(str(ruta_captura))

            # Hubo que cambiar el formato de la imagne para adjuntar al html a base64
            imagen_base64 = base64.b64encode(
                ruta_captura.read_bytes()
            ).decode("utf-8")

            # Recuperamos los elementos adicionales del reporte
            extras = getattr(reporte, "extras", [])

            # Se adjunta la captura al HTML
            extras.append(
                pytest_html.extras.png(
                    base64.b64encode(
                      ruta_captura.read_bytes()
                  ).decode("utf-8"),
                  name="Captura del error"
                )
            )

            # Guardamos los elementos adicionales actualizados
            reporte.extras = extras

