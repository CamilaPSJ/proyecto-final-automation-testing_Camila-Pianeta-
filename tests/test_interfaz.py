from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_interfaz_validar(usuario_login):
    espera = WebDriverWait(usuario_login, 10)

    boton_menu = espera.until(EC.visibility_of_element_located((By.ID, 'react-burger-menu-btn')))

    boton_filtro = espera.until(EC.visibility_of_element_located((By.CLASS_NAME, 'product_sort_container')))

    assert boton_menu.is_displayed(), 'ERROR: No se puede ver el menu'
    assert boton_filtro.is_displayed(), 'ERROR: No se encuentra el filtro'
#is_displayesd aca es booleano, si se activa va, si no va el error.

