from decimal import Decimal

import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from config.endpoints import Endpoints
from models.product import Product
from pages.base_page import BasePage
from pages.checkout_complete_page import CheckoutCompletePage


class CheckoutOverviewPage(BasePage):
    url = Endpoints.CHECKOUT_OVERVIEW
    ready_locator = (By.ID, "finish")

    ITEMS = (By.CSS_SELECTOR, "[data-test='inventory-item']")
    PRODUCT_NAME = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")
    PRODUCT_PRICE = (By.CSS_SELECTOR, "[data-test='inventory-item-price']")
    SUBTOTAL = (By.CSS_SELECTOR, "[data-test='subtotal-label']")
    TAX = (By.CSS_SELECTOR, "[data-test='tax-label']")
    TOTAL = (By.CSS_SELECTOR, "[data-test='total-label']")

    @allure.step("Прочитать товары на странице проверки заказа")
    def get_products(self) -> list[Product]:
        return [
            Product.from_text(
                card.find_element(*self.PRODUCT_NAME).text,
                card.find_element(*self.PRODUCT_PRICE).text,
            )
            for card in self.browser.find_elements(*self.ITEMS)
        ]

    def _amount(self, locator) -> Decimal:
        text = self.browser.find_element(*locator).text
        return Decimal(text.rsplit("$", 1)[1])

    @allure.step("Прочитать сумму товаров, налог и итог заказа")
    def get_totals(self) -> tuple[Decimal, Decimal, Decimal]:
        return (
            self._amount(self.SUBTOTAL),
            self._amount(self.TAX),
            self._amount(self.TOTAL),
        )

    @allure.step("Завершить оформление заказа")
    def finish(self) -> CheckoutCompletePage:
        self.wait.until(EC.element_to_be_clickable(self.ready_locator)).click()
        return CheckoutCompletePage(self.browser).wait_until_loaded()
