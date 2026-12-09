from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class InventarioPage:
    Items = (By.CLASS_NAME, 'inventory_item')
    Nombre = (By.CLASS_NAME, 'inventory_item_name')
    Precio = (By.CLASS_NAME, 'inventory_item_price')

    def __init__(self, navegador):
        self.navegador = navegador
        self.espera = WebDriverWait(navegador, 10)

    def obtener_titulo(self):
        return self.navegador.title

    def obtener_subtitulo(self):
        return self.navegador.find_element (By.CLASS_NAME, "title").text

    def objeto_inventario(self):
        return self.navegador.find_elements(*self.Items).text

#---
    def primer_producto(self):
        return self.objeto_inventario()[0]

    def nombre_producto(self):
        return self.primer_producto.find_elements(*self.Nombre).text

    def precio_producto(self):
        return self.primer_producto.find_elements(*self.Precio).text

