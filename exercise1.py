class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock

    def restock(self, quantity):
        self.stock += quantity


p = Product("Mouse", 150_000, 0)
p.restock(10)
print(p.stock)  # 10