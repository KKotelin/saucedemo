from typing import Self

import allure
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config.settings import TIMEOUT


class BasePage:
    url: str
    ready_locator: tuple[str, str]

    def __init__(self, browser: WebDriver):
        self.browser = browser
        self.wait = WebDriverWait(browser, TIMEOUT)

    @allure.step("Открыть страницу")
    def open(self) -> Self:
        self.browser.get(self.url)
        return self.wait_until_loaded()

    def wait_until_loaded(self) -> Self:
        self.wait.until(EC.url_to_be(self.url))
        self.wait.until(EC.visibility_of_element_located(self.ready_locator))
        return self
