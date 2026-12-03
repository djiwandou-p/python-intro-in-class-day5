class Product:
    def __init__(self, name, price, stock):
        if price < 0 or stock < 0:
            raise ValueError("price dan stock tidak boleh negatif")
        self.name = name
        self.price = price
        self.stock = stock

    def is_available(self):
        return self.stock > 0

    def apply_discount(self, percentage):
        if not 0 <= percentage <= 100:
            raise ValueError("percentage harus 0-100")
        self.price *= 1 - percentage / 100

    def display(self):
        status = "In Stock" if self.is_available() else "Out of Stock"
        return f"{self.name:<12} Rp {self.price:>12,.0f} [{status}]"


class Cart:
    def __init__(self):
        self.items = []

    def add_item(self, product, quantity=1):
        if not product.is_available():
            return False
        for line in self.items:
            if line["product"] is product:
                line["quantity"] += quantity
                return True
        self.items.append({"product": product, "quantity": quantity})
        return True

    def remove_item(self, product):
        self.items = [l for l in self.items if l["product"] is not product]

    def calculate_total(self):
        return sum(l["product"].price * l["quantity"] for l in self.items)

    def receipt(self):
        lines = [f'{l["quantity"]}x {l["product"].display()}' for l in self.items]
        lines.append(f"TOTAL: Rp {self.calculate_total():,.0f}")
        return "\n".join(lines)


if __name__ == "__main__":
    cart = Cart()
    cart.add_item(Product("Laptop", 15_000_000, 5))
    cart.add_item(Product("Mouse", 150_000, 20), 2)
    print(cart.receipt())
