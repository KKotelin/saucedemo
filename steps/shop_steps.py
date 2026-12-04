import allure

from config.settings import STANDARD_PASSWORD, STANDARD_USERNAME
from models.customer import Customer
from models.product import Product
from pages.cart_page import CartPage
from pages.checkout_overview_page import CheckoutOverviewPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


class ShopSteps:
    def __init__(self, browser):
        self.browser = browser

    @allure.step("Войти в магазин обычным пользователем")
    def login_as_standard_user(self) -> InventoryPage:
        return (
            LoginPage(self.browser).open().login(STANDARD_USERNAME, STANDARD_PASSWORD)
        )

    @allure.step("Подготовить корзину с выбранными товарами")
    def prepare_cart(
        self, product_slugs: tuple[str, ...]
    ) -> tuple[CartPage, list[Product]]:
        inventory = self.login_as_standard_user()
        expected_products = []
        for product_slug in product_slugs:
            expected_products.append(inventory.get_product(product_slug))
            inventory.add_to_cart(product_slug)
        return inventory.open_cart(), expected_products

    @allure.step("Подготовить заказ к итоговой проверке")
    def prepare_order(
        self, product_slugs: tuple[str, ...], customer: Customer
    ) -> tuple[CheckoutOverviewPage, list[Product]]:
        cart, expected_products = self.prepare_cart(product_slugs)
        overview = cart.checkout().fill_customer(customer).continue_to_overview()
        return overview, expected_products
