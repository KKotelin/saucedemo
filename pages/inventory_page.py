from typing import Self

import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select

from config.endpoints import Endpoints
from models.product import Product
from pages.base_page import BasePage
from pages.cart_page import CartPage
from pages.product_page import ProductPage


class InventoryPage(BasePage):
    url = Endpoints.INVENTORY
    ready_locator = (By.CSS_SELECTOR, "[data-test='inventory-item']")

    PRODUCT_NAME = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")
    PRODUCT_PRICE = (By.CSS_SELECTOR, "[data-test='inventory-item-price']")
    CART_LINK = (By.CSS_SELECTOR, "[data-test='shopping-cart-link']")
    CART_BADGE = (By.CSS_SELECTOR, "[data-test='shopping-cart-badge']")
    ITEMS = (By.CSS_SELECTOR, "[data-test='inventory-item']")
    SORT = (By.CSS_SELECTOR, "[data-test='product-sort-container']")
    TITLE_LINK = (By.CSS_SELECTOR, "a[data-test$='title-link']")
    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")

    def _get_card(self, product_slug: str):
        button = self.wait.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, f"button[id$='-{product_slug}']")
            )
        )
        return button.find_element(
            By.XPATH, "./ancestor::div[@data-test='inventory-item']"
        )

    @allure.step("Прочитать название и цену товара {product_slug} в каталоге")
    def get_product(self, product_slug: str) -> Product:
        card = self._get_card(product_slug)
        return Product.from_text(
            card.find_element(*self.PRODUCT_NAME).text,
            card.find_element(*self.PRODUCT_PRICE).text,
        )

    @allure.step("Прочитать товары в порядке отображения каталога")
    def get_products(self) -> list[Product]:
        return [
            Product.from_text(
                card.find_element(*self.PRODUCT_NAME).text,
                card.find_element(*self.PRODUCT_PRICE).text,
            )
            for card in self.browser.find_elements(*self.ITEMS)
        ]

    @allure.step("Открыть карточку товара {product_slug}")
    def open_product(self, product_slug: str) -> ProductPage:
        link = self._get_card(product_slug).find_element(*self.TITLE_LINK)
        product_id = link.get_attribute("id").split("_")[1]
        link.click()
        return ProductPage(self.browser, product_id).wait_until_loaded()

    @allure.step("Выбрать сортировку {value}")
    def sort_by(self, value: str) -> Self:
        select = Select(self.wait.until(EC.element_to_be_clickable(self.SORT)))
        select.select_by_value(value)
        self.wait.until(
            lambda browser: (
                browser.find_element(*self.SORT).get_property("value") == value
            )
        )
        return self

    @allure.step("Прочитать счётчик товаров в корзине")
    def get_cart_count(self) -> int:
        badges = self.browser.find_elements(*self.CART_BADGE)
        return int(badges[0].text) if badges else 0

    @allure.step("Выйти из аккаунта через меню")
    def logout(self):
        from pages.login_page import LoginPage

        self.wait.until(EC.element_to_be_clickable(self.MENU_BUTTON)).click()
        self.wait.until(EC.element_to_be_clickable(self.LOGOUT_LINK)).click()
        return LoginPage(self.browser).wait_until_loaded()

    @allure.step("Добавить товар {product_slug} в корзину")
    def add_to_cart(self, product_slug: str) -> Self:
        add_button = (By.ID, f"add-to-cart-{product_slug}")
        remove_button = (By.ID, f"remove-{product_slug}")
        self.wait.until(EC.element_to_be_clickable(add_button)).click()
        self.wait.until(EC.visibility_of_element_located(remove_button))
        return self

    @allure.step("Перейти в корзину")
    def open_cart(self) -> CartPage:
        self.wait.until(EC.element_to_be_clickable(self.CART_LINK)).click()
        return CartPage(self.browser).wait_until_loaded()
