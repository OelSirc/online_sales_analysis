from product import Product
from product_manager import ProductManager
from cart import Cart
import random

manager = ProductManager()

p1 = Product("Laptop PRO", 3500, 3)
p2 = Product("Wireless Mouse", 120, 15)
p3 = Product("Mechanical Keyboard", 400, 8)

manager.add_product(p1)
manager.add_product(p2)
manager.add_product(p3)

cart = Cart()

selected_products = random.sample(manager.products, 3)
for prod in selected_products:
    cart.add_to_cart(prod)

print("Cart items:")
cart.show_cart()
print("Cart total:", cart.total_price())