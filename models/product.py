class Product:
    def __init__(self, product_id, name, price, description, category):
        self.product_id = product_id
        self.name = name
        self.price = price
        self.description = description
        self.category = category
    def show_info(self):
        print(f"ID: {self.product_id}")
        print(f"Name: {self.name}")
        print(f"Price: {self.price}")
        print(f"Description: {self.description}")
        print(f"Category: {self.category}")