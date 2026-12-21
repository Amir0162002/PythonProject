class Warehouse:
    def __init__(self, warehouse_id, name):
        self.warehouse_id = warehouse_id
        self.name = name
        self.items = []
    def add_product(self, product, quantity):
        if quantity <= 0:
            print("Некорректное количество")
            return
        for item in self.items:
            if product.product_id == item["product"].product_id:
                item["quantity"] += quantity
                return
        self.items.append({
            "product": product,
            "quantity": quantity
        })
    def check_stock(self, product_id, quantity):
        if quantity <= 0:
            print("Некорректное количество")
            return False
        for item in self.items:
            if product_id == item["product"].product_id:
                if item["quantity"] >= quantity:
                    return True
        return False
    def remove_product(self, product_id, quantity):
        if not self.check_stock(product_id, quantity):
            return False
        for item in self.items:
            if product_id == item["product"].product_id:
                item["quantity"] -= quantity
                return True
    def show_stock(self):
        for item in self.items:
            product = item["product"]
            quantity = item["quantity"]
            print(f"Товар: {product.name}")
            print(f"Цена: {product.price} руб.")
            print(f"Количество: {quantity}")
            print("-" * 25)
    def return_product(self, product_id, quantity):
        if quantity <= 0:
            print("Некорректное количество")
            return False
        for item in self.items:
            if item["product"].product_id == product_id:
                item["quantity"] += quantity
                return True
        return False