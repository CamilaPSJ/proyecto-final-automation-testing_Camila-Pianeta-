from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.helpers import logger
from pages.InventarioPage import InventarioPage



def test_inventario_esta_disponible (InventarioPage):
    titulo = InventarioPage.obtener_titulo()
    # driver.title es una prop de selenium y busca el title en la seccion head
    sub_titulo = InventarioPage.obtener_subtitulo()
    # el .text se toma porque yo quiero guardar en mi variable sub_titulo el texto que voy encontrar ahi
    #si no despeus voy a comprar que los elementos sean igual y yo quiero el valor que contiene

    assert titulo =="Swag Labs", f'ERROR: Se esperaba obtener el titulo de ventana "Swag Labs", se obtuvo:{titulo}'

    assert sub_titulo == "Products", f'ERROR: Se esperaba obtener el titulo de seccion "Products", se obtuvo:{sub_titulo}'


def test_ver_productos(InventarioPage):
    productos = InventarioPage.objeto_inventario()

    assert len(productos) > 0, 'ERROR: No se encuentran productos'

def test_mostrar_primer_producto(InventarioPage):
    nombre = InventarioPage.precio_producto()
    precio = InventarioPage.nombre_producto()

    print(f'Nombre: {nombre} |  Nombre: {precio}')

    assert nombre!= '', 'ERROR: Este producto no tiene un nombre ingresado'
    assert precio != '', 'ERROR: Este producto no tiene un precio ingresado'
