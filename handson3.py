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
        if product.is_available():
            self.items.append(product)
            print(f"Added: {product.name}")
        else:
            print(f"Cannot add {product.name} out of stock")

    def remove_item(self, product):
        if product in self.items:
            self.items.remove(product)

    def calculate_total(self):
        return sum(item.price for item in self.items)


# --- Simulation ---
laptop = Product("Laptop", 15_000_000, 5)
mouse = Product("Mouse", 150_000, 20)
keyboard = Product("Keyboard", 500_000, 12)
headphone = Product("Headphone", 750_000, 0)
all_products = [laptop, mouse, keyboard, headphone]

mouse.apply_discount(10)  # 150.000 -> 135.000

print("--- Products ---")
for p in all_products:
    p.display()

cart = Cart()
print("\n--- Adding to cart ---")
for p in all_products:
    cart.add_item(p)

cart.remove_item(mouse)

print("\n--- After removing Mouse ---")
for item in cart.items:
    item.display()

print("\n--- TOTAL ---")
print(f"Rp {cart.calculate_total():,.0f}")