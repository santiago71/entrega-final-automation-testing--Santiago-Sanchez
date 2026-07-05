from selenium.webdriver.common.by import By
from page.base_page import BasePage
from utils.logger import logger

class CartPage(BasePage):

    CART_ITEMS = (By.CLASS_NAME, "cart_item")

    PRODUCT_NAME = (By.CLASS_NAME, "inventory_item_name")

    PRODUCT_PRICE = (By.CLASS_NAME, "inventory_item_price")

    def get_first_cart_product(self):

        product = self.driver.find_elements(*self.PRODUCT_NAME)[0].text

        logger.info(f"Primer producto del carrito: {product}")

        return product

    def get_cart_products(self):

        items = self.find_elements(self.CART_ITEMS)

        logger.info(f"Se encontraron {len(items)} productos en el carrito")

        products = []

        for item in items:

            name = item.find_element(*self.PRODUCT_NAME).text

            price = item.find_element(*self.PRODUCT_PRICE).text

            logger.info(f"Producto: {name} | Precio: {price}")

            products.append({"name": name,"price": price})

        return products
                   
    