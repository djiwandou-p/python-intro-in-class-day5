import pytest
from case_1_cart import Product, Cart
from case_2_library import Book, Library


def test_instances_independent():
    a, b = Product("A", 100, 1), Product("B", 200, 1)
    a.price = 50
    assert b.price == 200


def test_discount_and_total():
    p = Product("Laptop", 1000, 1)
    p.apply_discount(10)
    cart = Cart()
    cart.add_item(p, 2)
    assert cart.calculate_total() == 1800


def test_out_of_stock_rejected():
    cart = Cart()
    assert cart.add_item(Product("X", 10, 0)) is False


def test_invalid_discount():
    with pytest.raises(ValueError):
        Product("X", 10, 1).apply_discount(150)


def test_library_find():
    lib = Library()
    lib.add_book(Book("Clean Code", "Robert Martin"))
    assert len(lib.find_by_author("robert martin")) == 1
