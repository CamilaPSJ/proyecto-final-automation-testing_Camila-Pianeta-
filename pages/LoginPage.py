from selenium.webdriver.common.by import By

class LoginPage : 

    def  __init__(self, navegador):
        self.navegador = navegador
        self.username = (By.ID, "user-name")
        self.password = (By.ID, "password")
        self.login_button = (By.ID, "login-button")

    def ingresar_username(self, username):
        self.navegador.find_element(*self.username).send_keys(username)

    def ingresar_password(self,password):
        self.navegador.find_element(*self.password).send_keys(password)

    def hacer_login(self):
        self.navegador.find_element(*self.login_button).click()


