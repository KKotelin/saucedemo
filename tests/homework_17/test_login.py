import allure
import pytest

from config.settings import STANDARD_PASSWORD, STANDARD_USERNAME
from pages.login_page import LoginPage


@allure.title("Успешная авторизация обычного пользователя")
@allure.description("После входа открывается каталог с товарами.")
@pytest.mark.smoke
def test_successful_login(browser):
    inventory = LoginPage(browser).open().login(STANDARD_USERNAME, STANDARD_PASSWORD)
    with allure.step("Проверить открытие каталога и наличие товаров"):
        assert browser.current_url == inventory.url
        assert inventory.get_products(), "После авторизации каталог пуст"


@allure.title("Выход из аккаунта через боковое меню")
@allure.description("Logout возвращает пользователя на форму входа.")
def test_logout(browser, inventory):
    login = inventory.logout()
    with allure.step("Проверить возврат к форме входа"):
        assert browser.current_url == login.url
        assert login.is_form_visible()
