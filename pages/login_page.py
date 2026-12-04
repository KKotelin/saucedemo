from typing import Self

import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from config.endpoints import Endpoints
from pages.base_page import BasePage
from pages.inventory_page import InventoryPage


class LoginPage(BasePage):
    url = Endpoints.LOGIN

    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR = (By.CSS_SELECTOR, "[data-test='error']")
    ready_locator = USERNAME

    @allure.step("Отправить форму входа")
    def submit(self, username: str, password: str) -> Self:
        username_input = self.wait.until(
            EC.visibility_of_element_located(self.USERNAME)
        )
        username_input.clear()
        username_input.send_keys(username)

        password_input = self.browser.find_element(*self.PASSWORD)
        password_input.clear()
        password_input.send_keys(password)
        self.wait.until(EC.element_to_be_clickable(self.LOGIN_BUTTON)).click()
        return self

    @allure.step("Авторизоваться на SauceDemo")
    def login(self, username: str, password: str) -> InventoryPage:
        self.submit(username, password)

        return InventoryPage(self.browser).wait_until_loaded()

    @allure.step("Проверить отображение формы входа")
    def is_form_visible(self) -> bool:
        for locator in (self.USERNAME, self.PASSWORD, self.LOGIN_BUTTON):
            elements = self.browser.find_elements(*locator)
            if not elements or not elements[0].is_displayed():
                return False
        return True

    @allure.step("Прочитать ошибку авторизации")
    def get_error(self) -> str:
        return self.wait.until(EC.visibility_of_element_located(self.ERROR)).text
