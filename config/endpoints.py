from urllib.parse import urlencode, urljoin

from config.settings import BASE_URL


class Endpoints:
    LOGIN = urljoin(BASE_URL, "/")
    INVENTORY = urljoin(BASE_URL, "/inventory.html")
    PRODUCT = urljoin(BASE_URL, "/inventory-item.html")
    CART = urljoin(BASE_URL, "/cart.html")
    CHECKOUT = urljoin(BASE_URL, "/checkout-step-one.html")
    CHECKOUT_OVERVIEW = urljoin(BASE_URL, "/checkout-step-two.html")
    CHECKOUT_COMPLETE = urljoin(BASE_URL, "/checkout-complete.html")

    @classmethod
    def product(cls, product_id: str) -> str:
        return f"{cls.PRODUCT}?{urlencode({'id': product_id})}"
