# Hands-On 2: Add Methods to Product

class Product:
    def __init__(self, name, price, stock):
        self.name  = name
        self.price = price
        self.stock = stock

    # TODO 1: add is_available(self)

    # TODO 2: add apply_discount(self, percentage)

    # TODO 3: add display(self)


# --- Test your methods ---

products = [
    Product("Laptop",    15_000_000, 5),
    Product("Mouse",        150_000, 0),   # out of stock
    Product("Keyboard",     500_000, 12),
]

# TODO 4: call display() on each product

# TODO 5: apply a 20% discount to the Laptop, then display it again

# TODO 6: print only the available products using is_available()