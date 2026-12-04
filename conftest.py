import logging
from collections.abc import Iterator

import allure
import pytest
from selenium import webdriver
from selenium.common.exceptions import WebDriverException

from config.settings import PAGE_LOAD_TIMEOUT
from models.customer import Customer
from steps.shop_steps import ShopSteps

BROWSER_KEY = pytest.StashKey[webdriver.Chrome]()


def pytest_addoption(parser):
    parser.addoption(
        "--headless",
        action="store_true",
        default=False,
        help="Запускать Chrome без видимого окна.",
    )


@pytest.fixture
def browser(request) -> Iterator[webdriver.Chrome]:
    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1440,1000")
    options.add_experimental_option(
        "prefs",
        {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.password_manager_leak_detection": False,
        },
    )
    if request.config.getoption("--headless"):
        options.add_argument("--headless=new")

    driver = webdriver.Chrome(options=options)
    try:
        request.node.stash[BROWSER_KEY] = driver
        driver.set_page_load_timeout(PAGE_LOAD_TIMEOUT)
        yield driver
    finally:
        driver.quit()


@pytest.fixture
def shop(browser) -> ShopSteps:
    return ShopSteps(browser)


@pytest.fixture
def inventory(shop):
    return shop.login_as_standard_user()


@pytest.fixture
def customer() -> Customer:
    return Customer(first_name="Ivan", last_name="Petrov", postal_code="123456")


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.failed and report.when in ("setup", "call"):
        driver = item.stash.get(BROWSER_KEY, None)
        if driver is not None:
            try:
                allure.attach(
                    driver.get_screenshot_as_png(),
                    name=f"failure-{report.when}",
                    attachment_type=allure.attachment_type.PNG,
                )
            except WebDriverException:
                logging.getLogger(__name__).warning(
                    "Не удалось снять скриншот: браузер недоступен.", exc_info=True
                )
