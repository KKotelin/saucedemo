import allure
import pytest

from config.settings import STANDARD_PASSWORD, STANDARD_USERNAME
from pages.login_page import LoginPage


@allure.title("Название и цена товара в корзине совпадают с каталогом: {product_slug}")
@allure.description(
    "Прочитать данные товара в каталоге, добавить его в корзину "
    "и сравнить название и цену с исходными данными."
)
@pytest.mark.smoke
@pytest.mark.parametrize(
    "product_slug",
    ["sauce-labs-backpack", "sauce-labs-bike-light"],
    ids=["backpack", "bike-light"],
)
def test_cart_product_matches_inventory(browser, product_slug):
    inventory = LoginPage(browser).open().login(STANDARD_USERNAME, STANDARD_PASSWORD)
    expected_product = inventory.get_product(product_slug)

    cart = inventory.add_to_cart(product_slug).open_cart()
    products = cart.get_products()

    with allure.step("Проверить количество, название и цену товара в корзине"):
        assert len(products) == 1, f"Ожидался один товар, получено: {len(products)}"
        actual_product = products[0]
        assert actual_product.name == expected_product.name, (
            f"Название в корзине: {actual_product.name!r}; "
            f"в каталоге: {expected_product.name!r}"
        )
        assert actual_product.price == expected_product.price, (
            f"Цена в корзине: {actual_product.price}; "
            f"в каталоге: {expected_product.price}"
        )
