from typing import Self

import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from config.endpoints import Endpoints
from models.product import Product
from pages.base_page import BasePage
from pages.checkout_page import CheckoutPage


class CartPage(BasePage):
    url = Endpoints.CART
    ready_locator = (By.CSS_SELECTOR, "[data-test='cart-list']")

    ITEMS = (By.CSS_SELECTOR, "[data-test='inventory-item']")
    PRODUCT_NAME = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")
    PRODUCT_PRICE = (By.CSS_SELECTOR, "[data-test='inventory-item-price']")
    CHECKOUT_BUTTON = (By.ID, "checkout")
    CART_BADGE = (By.CSS_SELECTOR, "[data-test='shopping-cart-badge']")

    @allure.step("Прочитать товары в корзине")
    def get_products(self) -> list[Product]:
        return [
            Product.from_text(
                card.find_element(*self.PRODUCT_NAME).text,
                card.find_element(*self.PRODUCT_PRICE).text,
            )
            for card in self.browser.find_elements(*self.ITEMS)
        ]

    @allure.step("Удалить товар {product_slug} из корзины")
    def remove_product(self, product_slug: str) -> Self:
        locator = (By.ID, f"remove-{product_slug}")
        self.wait.until(EC.element_to_be_clickable(locator)).click()
        self.wait.until(EC.invisibility_of_element_located(locator))
        return self

    @allure.step("Прочитать счётчик товаров в корзине")
    def get_cart_count(self) -> int:
        badges = self.browser.find_elements(*self.CART_BADGE)
        return int(badges[0].text) if badges else 0

    @allure.step("Перейти к оформлению заказа")
    def checkout(self) -> CheckoutPage:
        self.wait.until(EC.element_to_be_clickable(self.CHECKOUT_BUTTON)).click()
        return CheckoutPage(self.browser).wait_until_loaded()
