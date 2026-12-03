class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock


product1 = Product("Laptop", 15_000_000, 10)
product2 = Product("Mouse", 150_000, 50)
product3 = Product("Keyboard", 500_000, 25)

for p in (product1, product2, product3):
    print(f"{p.name} price={p.price} stock={p.stock}")

product1.price = 14_000_000
print("\nAfter price update on Laptop:")
print(f"{product1.name} price={product1.price} stock={product1.stock}")
print(f"{product2.name} price={product2.price} stock={product2.stock} (unchanged)")
print(f"{product3.name} price={product3.price} stock={product3.stock} (unchanged)")

products = [product1, product2, product3]
print("\nSummary:")
for p in products:
    print(f"- {p.name}: Rp {p.price:,} ({p.stock} pcs)")