import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.helpers import logger
from pages.LoginPage import LoginPage
from data.datos import datos_login
# Los modulos son con minuscula al principio, son "troncos" por asi decir
# Las clase con Mayuscula al princpio, son "ramas"

@pytest.mark.parametrize("usuario, password", datos_login)
def login_data_bundle(navegador,usuario,password):
    login_page = LoginPage(navegador)
    login_page.login(usuario, password)

    assert "inventory" in navegador.current_url



def test_login_exitoso(navegador):
    logger.info("Iniciando login de forma tradicional %s")

    navegador.get("https://www.saucedemo.com/")
    espera = WebDriverWait(navegador, 10) 

    espera.until(EC.visibility_of_element_located((By.ID, "user-name"))) 
    #1 parentesis para until,1 para el EC y uno para el By
    logger.info("Iniciando login con usuario... %s")
    navegador.find_element(By.ID, "user-name").send_keys("standard_user",)

    espera.until(EC.visibility_of_element_located((By.ID, "password")))
    logger.info("Iniciando login con contraseña... %s")
    navegador.find_element(By.ID, "password").send_keys("secret_sauce",)

    espera.until(EC.element_to_be_clickable((By.ID, "login-button")))
    logger.info("Seleccionando el boton de login... %s")
    navegador.find_element(By.ID, "login-button").click()
    #ID aca seria un tipo de localizador (una constante de Selenium), por eso se pone con mayusucla
    #lo mismo pasaria con TAG_NAME,CLASS_NAME,NAME,etc

    espera.until(EC.url_contains("/inventory.html"))
    assert "/inventory" in navegador.current_url, "ERROR: No se encuentra en /inventory.html"

def test_login_page_exitoso(navegador):

        login = LoginPage(navegador)
        navegador.get("https://www.saucedemo.com/")
       
        username = "standard_user"
        password = "secret_sauce"

        logger.info("Probando la funcionalidad POM")

        logger.info("Iniciando login con usuario: %s", username)
        login.ingresar_username(username)

        logger.info("Iniciando login con contraseña")
        login.ingresar_password(password)

        logger.info("Seleccionando el botón de login")
        login.hacer_login()

        assert "/inventory" in login.navegador.current_url, "ERROR: No se encuentra en /inventory.html con la funcionalidad POM"

def test_fallo_intencional(navegador):
    logger.info("Forzando un fallo intencional para probar los reportes y screenshots correctamente... %s")
    navegador.get("https://www.saucedemo.com/")

    assert 1 == 2, "FALLO INTENCIONAL: prueba de screenshots automaticas"