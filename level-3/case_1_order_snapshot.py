from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal


@dataclass
class Product:
    name: str
    price: Decimal
    stock: int = 0

    def __post_init__(self) -> None:
        self.price = Decimal(self.price)
        if self.price < 0 or self.stock < 0:
            raise ValueError("price/stock tidak boleh negatif")

    def is_available(self) -> bool:
        return self.stock > 0

    def apply_discount(self, percentage: int | Decimal) -> None:
        if not 0 <= percentage <= 100:
            raise ValueError("percentage harus 0-100")
        self.price = self.price * (Decimal(100) - Decimal(percentage)) / Decimal(100)


@dataclass(frozen=True)
class OrderLine:
    name: str
    unit_price: Decimal
    quantity: int

    @property
    def subtotal(self) -> Decimal:
        return self.unit_price * self.quantity


@dataclass
class Cart:
    _lines: dict[str, tuple[Product, int]] = field(default_factory=dict)

    def add(self, product: Product, quantity: int = 1) -> None:
        if quantity <= 0:
            raise ValueError("quantity harus > 0")
        current = self._lines.get(product.name, (product, 0))[1]
        if current + quantity > product.stock:
            raise ValueError(f"stok {product.name} tidak cukup")
        self._lines[product.name] = (product, current + quantity)

    def snapshot(self) -> tuple[OrderLine, ...]:
        return tuple(OrderLine(p.name, p.price, q) for p, q in self._lines.values())


@dataclass(frozen=True)
class Order:
    customer: str
    lines: tuple[OrderLine, ...]

    @classmethod
    def from_cart(cls, customer: str, cart: Cart) -> "Order":
        return cls(customer, cart.snapshot())

    @property
    def total(self) -> Decimal:
        return sum((l.subtotal for l in self.lines), Decimal(0))

    def summary(self) -> str:
        return f"{self.customer}: {len(self.lines)} item, total Rp {self.total:,.0f}"
