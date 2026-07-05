from selenium.webdriver.common.by import By
from utils.logger import logger
from page.base_page import BasePage


class LoginPage(BasePage):

    USERNAME_INPUT = (By.ID, "user-name")

    PASSWORD_INPUT = (By.ID, "password")

    LOGIN_BUTTON = (By.ID, "login-button")
    
    ERROR_MESSAGE = (By.CSS_SELECTOR, '[data-test="error"]')


    def open_page(self):
        
        logger.info("Abriendo la página de SauceDemo")
        self.driver.get("https://www.saucedemo.com/")


    def enter_username(self, username):
        
        logger.info(f"Ingresando usuario: {username}")
        self.write(self.USERNAME_INPUT, username)


    def enter_password(self, password):
        
        logger.info("Ingresando contraseña")
        self.write(self.PASSWORD_INPUT, password)


    def click_login(self):
        
        logger.info("Presionando botón Login")
        self.click(self.LOGIN_BUTTON)


    def login(self, username, password):
        
        logger.info("Iniciando proceso de autenticación")

        self.open_page()

        self.enter_username(username)

        self.enter_password(password)

        self.click_login()
        
        logger.info("Proceso de autenticación finalizado")
        
    def get_error_message(self):
        
        return self.get_text(self.ERROR_MESSAGE)     
    
    def is_login_succesful(self):
        
        return ("inventory.html" in self.get_current_url())
    
    
