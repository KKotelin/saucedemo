import allure
import pytest
from selenium.webdriver.common.by import By

from config.settings import STANDARD_PASSWORD, STANDARD_USERNAME
from pages.login_page import LoginPage


@allure.title("Поиск элементов с использованием разных локаторов")
@allure.description(
    "После авторизации найти элементы шестью основными стратегиями, "
    "десятью вариантами XPath и двенадцатью вариантами CSS. "
    "Ошибка поиска любого элемента приводит к падению теста."
)
@pytest.mark.smoke
def test_locators(browser):
    LoginPage(browser).open().login(STANDARD_USERNAME, STANDARD_PASSWORD)

    with allure.step("Поиск с помощью основных локаторов"):
        browser.find_element(By.ID, "item_4_img_link")
        browser.find_element(By.NAME, "add-to-cart-sauce-labs-fleece-jacket")
        browser.find_element(By.CLASS_NAME, "title")
        browser.find_element(By.TAG_NAME, "div")
        browser.find_element(By.LINK_TEXT, "Sauce Labs Bolt T-Shirt")
        browser.find_element(By.PARTIAL_LINK_TEXT, " Labs Bolt")

    with allure.step("Поиск с помощью XPath"):
        browser.find_element(By.XPATH, "//div[@data-test='inventory-item-name']")
        browser.find_element(By.XPATH, "//div[text()='Sauce Labs Backpack']")
        browser.find_element(By.XPATH, "//button[contains(@id, 'add-to-cart')]")
        browser.find_element(By.XPATH, "//div[contains(text(), 'Backpack')]")
        browser.find_element(
            By.XPATH,
            "//button[@name='add-to-cart-sauce-labs-backpack' "
            "and @id='add-to-cart-sauce-labs-backpack']",
        )

    with allure.step("Поиск по осям XPath"):
        browser.find_element(
            By.XPATH,
            "//div[text()='Sauce Labs Backpack']"
            "/ancestor::div[@class='inventory_item']",
        )
        browser.find_element(
            By.XPATH, "//div[@class='inventory_list']/descendant::button"
        )
        browser.find_element(
            By.XPATH,
            "//div[text()='Sauce Labs Backpack']"
            "/following::div[@class='inventory_item_price']",
        )
        browser.find_element(By.XPATH, "//div[text()='Sauce Labs Backpack']/parent::a")
        browser.find_element(
            By.XPATH,
            "//button[@id='add-to-cart-sauce-labs-backpack']"
            "/preceding::div[@data-test='inventory-item-name']",
        )

    with allure.step("Поиск с помощью CSS-селекторов"):
        browser.find_element(By.CSS_SELECTOR, ".inventory_item")
        browser.find_element(By.CSS_SELECTOR, ".btn.btn_primary")
        browser.find_element(By.CSS_SELECTOR, ".inventory_item .inventory_item_name")
        browser.find_element(By.CSS_SELECTOR, "#add-to-cart-sauce-labs-backpack")
        browser.find_element(By.CSS_SELECTOR, "footer")
        browser.find_element(By.CSS_SELECTOR, "button.btn")
        browser.find_element(By.CSS_SELECTOR, "[data-test='inventory-item-name']")
        browser.find_element(By.CSS_SELECTOR, "[class~='btn']")
        browser.find_element(By.CSS_SELECTOR, "[data-test|='add']")
        browser.find_element(By.CSS_SELECTOR, "[data-test^='add-to-cart']")
        browser.find_element(By.CSS_SELECTOR, "[data-test$='labs-backpack']")
        browser.find_element(By.CSS_SELECTOR, "[data-test*='cart-sauce']")
