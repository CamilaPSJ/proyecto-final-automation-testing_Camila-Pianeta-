from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class CarritoPage:
    BotonAgregar = (By.XPATH, '(//div[@class="inventory_item"])[1]//button')
    BotonRemover = (By.XPATH, '(//div[@class="inventory_item"])[1]//button')
    NombrePrimerProducto = (By.XPATH, '(//div[@class="inventory_item"])[1]//div[@class="inventory_item_name"]')
    EnlaceCarrito = (By.CLASS_NAME, 'shopping_cart_link')
    ContadorCarrito = (By.CLASS_NAME, 'shopping_cart_badge')
    ItemsCarrito = (By.CLASS_NAME, 'cart_item')
    ProductosNombreCarrito = (By.CLASS_NAME, 'inventory_item_name')    
    ProductosPosible = ['Sauce Labs Backpack' , 'Sauce Labs Bike Light' , 'Sauce Labs Bolt T-Shirt' , 'Sauce Labs Fleece Jacket' , 'Sauce Labs Onesie' , 'Test.allTheThings() T-Shirt (Red)']

    def __init__(self, navegador):
        self.navegador = navegador
        self.espera = WebDriverWait(navegador, 10)


    def Boton_Agregar(self):
        return self.espera.until(EC.element_to_be_clickable(self.BotonAgregar))

    def Boton_Remover(self):
        return self.navegador.find_element(*self.BotonRemover)

    def Nombre_Primer_Producto(self):
        return self.navegador.find_element(*self.NombrePrimerProducto).text

    def Contador_Carrito(self):
        return self.espera.until(EC.visibility_of_element_located(self.ContadorCarrito)).text

    def Ir_Al_Carrito(self):
        self.navegador.find_element(*self.EnlaceCarrito).click()
        self.espera.until(EC.url_contains('/cart.html'))

    def Obtener_Url(self):
        return self.navegador.current_url

    def Nombres_Productos_Carrito(self):
        items = self.espera.until(EC.presence_of_all_elements_located(self.ItemsCarrito))
        return [item.find_element(*self.ProductosNombreCarrito).text for item in items]