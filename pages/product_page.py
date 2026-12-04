import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from config.endpoints import Endpoints
from models.product import Product
from pages.base_page import BasePage


class ProductPage(BasePage):
    ready_locator = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")

    PRICE = (By.CSS_SELECTOR, "[data-test='inventory-item-price']")
    BACK_TO_PRODUCTS = (By.ID, "back-to-products")

    def __init__(self, browser, product_id: str):
        super().__init__(browser)
        self.url = Endpoints.product(product_id)

    @allure.step("Прочитать название и цену в карточке товара")
    def get_product(self) -> Product:
        return Product.from_text(
            self.browser.find_element(*self.ready_locator).text,
            self.browser.find_element(*self.PRICE).text,
        )

    @allure.step("Вернуться из карточки товара в каталог")
    def back_to_products(self):
        from pages.inventory_page import InventoryPage

        self.wait.until(EC.element_to_be_clickable(self.BACK_TO_PRODUCTS)).click()
        return InventoryPage(self.browser).wait_until_loaded()
