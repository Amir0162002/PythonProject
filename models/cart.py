class Cart:
    def __init__(self, customer_id):
        self.customer_id = customer_id
        self.items = []
    def add_item(self, product, quantity):
        if quantity <= 0:
            print("Некоректное количество")
            return
        for item in self.items:
            if product.product_id == item["product"].product_id:
                item["quantity"] += quantity
                return
        self.items.append({
            "product": product,
            "quantity": quantity
        })

    def calculate_total(self):
        total = 0
        for item in self.items:
            total += item["product"].price * item["quantity"]
        return total
    def show_cart(self):
        for item in self.items:
            product = item["product"]
            quantity = item["quantity"]

            print(f"Товар: {product.name}")
            print(f"Цена: {product.price} руб.")
            print(f"Количество: {quantity}")
            print(f"Сумма: {product.price * quantity} руб.")
            print("-" * 25)

        print(f"Итого: {self.calculate_total()} руб.")
    def remove_item(self, product_id):
        for item in self.items:
            product = item["product"]
            if product.product_id == product_id:
                self.items.remove(item)
                return
        print("Товар не найден")

    def clear_cart(self):
        self.items.clear()