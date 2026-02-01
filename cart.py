class Cart:
    def __init__(self):
        self.cart_items = []

    def add_to_cart(self, product):
        self.cart_items.append(product)

    def show_cart(self):
        if not self.cart_items:
            print("Cart is empty.")
            return

        for item in self.cart_items:
            print(item.display_info())

    def total_price(self):
        return sum(p.price * 1 for p in self.cart_items)
    