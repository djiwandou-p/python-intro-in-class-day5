class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock

    def is_available(self):
        return self.stock > 0

    def apply_discount(self, percentage):
        self.price *= (1 - percentage / 100)

    def display(self):
        status = "In Stock" if self.is_available() else "Out of Stock"
        print(f"{self.name:<20} Rp {self.price:>12,.0f} [{status}]")