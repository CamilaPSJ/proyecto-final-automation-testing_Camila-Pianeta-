from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.CarritoPage import CarritoPage


def test_carrito_agregar_productos(CarritoPage):
    CarritoPage.Boton_Agregar().click()
    texto = CarritoPage.Boton_Remover().text.lower()

    assert texto == 'remove', f'ERROR: El botón no se actualizó a "Remove", se obtuvo: {texto}'



def test_carrito_verificar_contador_productos(CarritoPage):
    CarritoPage.Boton_Agregar().click()
    contadorCarrito = CarritoPage.Contador_Carrito()

    assert contadorCarrito == "1", f'ERROR: Se esperaba 1, obtuvo {contadorCarrito}'



def test_carrito_navegar(CarritoPage):
    CarritoPage.Boton_Agregar().click()
    CarritoPage.Ir_Al_Carrito()

    URL = CarritoPage.Obtener_Url()
    assert "/cart.html" in URL , "ERROR: No se encuentra en /cart.html"



def test_carrito_comprobar_productos(CarritoPage):
    nombre_agregado = CarritoPage.Nombre_Primer_Producto()
    CarritoPage.Boton_Agregar().click()
    CarritoPage.Ir_Al_Carrito()

    productos_en_carrito = CarritoPage.Nombres_Productos_Carrito()

    assert nombre_agregado in productos_en_carrito, (
        f'ERROR: "{nombre_agregado}" no está en el carrito. Contenido: {productos_en_carrito}'
    )
    assert nombre_agregado in CarritoPage.ProductosPosible, (
        f'ERROR: "{nombre_agregado}" no está en la lista de productos posibles'
    )
