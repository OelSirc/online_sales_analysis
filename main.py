from product import Product
from product_manager import ProductManager

manager = ProductManager()

p1 = Product("Laptop PRO", 3500, 3)
p2 = Product("Wireless Mouse", 120, 15)
p3 = Product("Mechanical Keyboard", 400, 8)

manager.add_product(p1)
manager.add_product(p2)
manager.add_product(p3)
