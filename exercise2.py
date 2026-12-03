class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock

    def is_available(self):
        return self.stock > 0

    def apply_discount(self, percentage):
        self.price = self.price - self.price * percentage / 100

    def display(self):
        status = "In Stock" if self.is_available() else "Out of Stock"
        print(f"{self.name:<12} Rp {self.price:>12,.0f} [{status}]")

class Cart:
    def __init__(self):
        self.items = []

    def add_item(self, product):
        self.items.append(product)

    def show_items(self):
        for item in self.items:
            item.display()


cart = Cart()
cart.add_item(Product("Laptop", 15_000_000, 5))
cart.add_item(Product("Mouse", 150_000, 20))
cart.show_items()