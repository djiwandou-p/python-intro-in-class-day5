class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock

    def is_available(self):
        return self.stock > 0

    def apply_discount(self, percentage):
        self.price *= 1 - percentage / 100

    def display(self):
        status = "In Stock" if self.is_available() else "Out of Stock"
        print(f"{self.name:<12} Rp {self.price:>12,.0f} [{status}]")


if __name__ == "__main__":
    products = [
        Product("Laptop", 15_000_000, 5),
        Product("Mouse", 150_000, 0),
        Product("Keyboard", 500_000, 12),
    ]
    for p in products:
        p.display()
    products[0].apply_discount(20)
    print("--- Available only ---")
    for p in products:
        if p.is_available():
            p.display()
