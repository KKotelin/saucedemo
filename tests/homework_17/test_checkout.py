import allure
import pytest


@allure.title("Отмена оформления возвращает в корзину с сохранением товара")
@allure.description("Cancel на форме покупателя сохраняет состав корзины.")
def test_cancel_checkout_preserves_cart(browser, shop):
    cart, expected = shop.prepare_cart(("sauce-labs-backpack",))
    returned_cart = cart.checkout().cancel()
    with allure.step("Проверить страницу корзины и сохранённые данные"):
        assert browser.current_url == returned_cart.url
        assert returned_cart.get_products() == expected


@allure.title("На странице проверки заказа отображаются выбранные товары")
@allure.description(
    "После ввода данных покупателя названия и цены товаров совпадают с каталогом."
)
def test_checkout_overview_contains_selected_products(shop, customer):
    overview, expected_products = shop.prepare_order(
        ("sauce-labs-backpack", "sauce-labs-bike-light"), customer
    )
    with allure.step("Сравнить состав заказа с каталогом"):
        assert overview.get_products() == expected_products


@allure.title("Успешное оформление заказа очищает корзину")
@allure.description(
    "Finish показывает подтверждение; после возврата в каталог корзина пуста."
)
@pytest.mark.smoke
def test_complete_order(shop, customer):
    overview, _ = shop.prepare_order(("sauce-labs-backpack",), customer)
    complete = overview.finish()
    with allure.step("Проверить подтверждение заказа"):
        assert complete.get_confirmation() == "Thank you for your order!"
    inventory = complete.back_home()
    with allure.step("Проверить очистку корзины после заказа"):
        assert inventory.get_cart_count() == 0
        assert inventory.open_cart().get_products() == []
