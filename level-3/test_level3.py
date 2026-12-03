from decimal import Decimal
import pytest
from case_1_order_snapshot import Product, Cart, Order
from case_2_inventory_service import InventoryService


def test_order_total_is_snapshot():
    p = Product("Laptop", Decimal("1000"), 5)
    cart = Cart()
    cart.add(p, 2)
    order = Order.from_cart("Budi", cart)
    p.apply_discount(50)
    assert order.total == Decimal("2000")


def test_cart_respects_stock():
    cart = Cart()
    with pytest.raises(ValueError):
        cart.add(Product("X", Decimal("1"), 1), 2)


class FakeNotifier:
    def __init__(self):
        self.messages = []

    def send(self, message):
        self.messages.append(message)


def test_low_stock_notification():
    n = FakeNotifier()
    svc = InventoryService(n, low_stock_threshold=3)
    svc.restock("SKU1", 5)
    svc.sell("SKU1", 3)
    assert svc.stock_of("SKU1") == 2
    assert n.messages == ["LOW STOCK: SKU1 tersisa 2"]
