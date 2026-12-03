# Hands-On: Simple Shop System

class Product:
    def __init__(self, name, price, stock):
        # YOUR CODE HERE
        pass

    def is_available(self):
        # YOUR CODE HERE
        pass

    def apply_discount(self, percentage):
        # YOUR CODE HERE
        pass

    def display(self):
        # YOUR CODE HERE
        pass


class Cart:
    def __init__(self):
        # YOUR CODE HERE — initialize an empty items list
        pass

    def add_item(self, product):
        # YOUR CODE HERE — only add if product.is_available()
        # print a message if the product is out of stock
        pass

    def remove_item(self, product):
        # YOUR CODE HERE
        pass

    def calculate_total(self):
        # YOUR CODE HERE
        pass


# --- Simulation ---
# TODO: Create at least 4 products (one should be out of stock)
# TODO: Apply a discount to one product
# TODO: Try adding all products to the cart
# TODO: Remove one product from the cart
# TODO: Display all remaining cart items and print the total