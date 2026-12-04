from typing import Self

import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from config.endpoints import Endpoints
from models.customer import Customer
from pages.base_page import BasePage
from pages.checkout_overview_page import CheckoutOverviewPage


class CheckoutPage(BasePage):
    url = Endpoints.CHECKOUT
    ready_locator = (By.ID, "first-name")

    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE = (By.ID, "continue")
    CANCEL = (By.ID, "cancel")
    ERROR = (By.CSS_SELECTOR, "[data-test='error']")

    @allure.step("Заполнить данные покупателя")
    def fill_customer(self, customer: Customer) -> Self:
        for locator, value in (
            (self.ready_locator, customer.first_name),
            (self.LAST_NAME, customer.last_name),
            (self.POSTAL_CODE, customer.postal_code),
        ):
            field = self.browser.find_element(*locator)
            field.clear()
            field.send_keys(value)
        return self

    @allure.step("Отправить данные покупателя")
    def submit(self) -> Self:
        self.wait.until(EC.element_to_be_clickable(self.CONTINUE)).click()
        return self

    @allure.step("Перейти к проверке заказа")
    def continue_to_overview(self) -> CheckoutOverviewPage:
        self.submit()
        return CheckoutOverviewPage(self.browser).wait_until_loaded()

    @allure.step("Прочитать ошибку заполнения данных")
    def get_error(self) -> str:
        return self.wait.until(EC.visibility_of_element_located(self.ERROR)).text

    @allure.step("Отменить оформление заказа")
    def cancel(self):
        from pages.cart_page import CartPage

        self.wait.until(EC.element_to_be_clickable(self.CANCEL)).click()
        return CartPage(self.browser).wait_until_loaded()
