from product import Product
from product_manager import ProductManager
from cart import Cart
import random

manager = ProductManager()

p1 = Product("Laptop", 3000, 5)
p2 = Product("Mouse", 50, 20)
p3 = Product("Keyboard", 150, 10)
p4 = Product("Monitor", 900, 7)

manager.add_product(p1)
manager.add_product(p2)
manager.add_product(p3)
manager.add_product(p4)

print("Available products:")
manager.display_products()
print("Total inventory value:", manager.total_value())

cart = Cart()

selected_products = random.sample(manager.products, 3)
for prod in selected_products:
    cart.add_to_cart(prod)

print("\nCart items:")
cart.show_cart()
print("Cart total:", cart.total_price())
