import allure
import pytest


@allure.title("Данные карточки товара совпадают с каталогом")
@allure.description(
    "Название и цена выбранного товара сохраняются при открытии карточки."
)
def test_product_details_match_inventory(inventory):
    expected = inventory.get_product("sauce-labs-backpack")
    details = inventory.open_product("sauce-labs-backpack")
    with allure.step("Сравнить название и цену"):
        assert details.get_product() == expected


@allure.title("Возврат из карточки товара в каталог")
@allure.description(
    "Кнопка Back to products открывает каталог с исходным списком товаров."
)
def test_back_to_inventory(browser, inventory):
    expected_products = inventory.get_products()
    returned_inventory = inventory.open_product(
        "sauce-labs-backpack"
    ).back_to_products()
    with allure.step("Проверить адрес каталога и список товаров"):
        assert browser.current_url == returned_inventory.url
        assert returned_inventory.get_products() == expected_products


@allure.title("Сортировка каталога по названию от Z до A")
@allure.description("Проверить обратный алфавитный порядок и сохранение всех товаров.")
def test_sort_by_name(inventory):
    original = inventory.get_products()
    actual = inventory.sort_by("za").get_products()
    with allure.step("Сравнить полный список с ожидаемым порядком названий"):
        assert original, "Исходный каталог пуст"
        assert actual == sorted(
            original, key=lambda product: product.name, reverse=True
        )


@allure.title("Сортировка каталога по возрастанию цены")
@allure.description(
    "Проверить порядок цен от низкой к высокой и сохранение всех товаров."
)
def test_sort_by_price(inventory):
    original = inventory.get_products()
    actual = inventory.sort_by("lohi").get_products()
    with allure.step("Сравнить полный список с ожидаемым порядком цен"):
        assert original, "Исходный каталог пуст"
        assert actual == sorted(original, key=lambda product: product.price)


@allure.title("Добавление товаров обновляет счётчик корзины")
@allure.description("Проверить изменение количества товаров с 0 до 1 и затем до 2.")
@pytest.mark.smoke
def test_add_products_updates_cart_badge(inventory):
    with allure.step("Проверить пустую корзину"):
        assert inventory.get_cart_count() == 0
    inventory.add_to_cart("sauce-labs-backpack")
    with allure.step("Проверить счётчик после первого товара"):
        assert inventory.get_cart_count() == 1
    inventory.add_to_cart("sauce-labs-bike-light")
    with allure.step("Проверить счётчик после второго товара"):
        assert inventory.get_cart_count() == 2
