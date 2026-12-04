import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from config.endpoints import Endpoints
from pages.base_page import BasePage


class CheckoutCompletePage(BasePage):
    url = Endpoints.CHECKOUT_COMPLETE
    ready_locator = (By.CSS_SELECTOR, "[data-test='complete-header']")

    BACK_HOME = (By.ID, "back-to-products")

    @allure.step("Прочитать подтверждение оформления заказа")
    def get_confirmation(self) -> str:
        return self.browser.find_element(*self.ready_locator).text

    @allure.step("Вернуться в каталог после оформления заказа")
    def back_home(self):
        from pages.inventory_page import InventoryPage

        self.wait.until(EC.element_to_be_clickable(self.BACK_HOME)).click()
        return InventoryPage(self.browser).wait_until_loaded()
