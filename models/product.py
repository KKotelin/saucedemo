from dataclasses import dataclass
from decimal import Decimal
from typing import Self


@dataclass(frozen=True)
class Product:
    name: str
    price: Decimal

    @classmethod
    def from_text(cls, name: str, price: str) -> Self:
        return cls(name=name, price=Decimal(price.removeprefix("$")))
