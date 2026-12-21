from models import warehouse
from models.cart import Cart
from models.product import Product
from models.customer import Customer
from models.warehouse import Warehouse

customer1 = Customer(1, "Амир", "+79991234567")

customer1.show_info()
product1 = Product(
    1,
    "Ноутбук",
    75000,
    "Игровой ноутбук",
    "Электроника"

)
product1.show_info()
cart = Cart(customer_id =1)
cart.add_item(product1, 2)
cart.show_cart()
cart.remove_item(1)
cart.show_cart()
cart.add_item(product1, 1)
cart.show_cart()
warehouse1 = Warehouse(1, "Главный склад")
print(warehouse1.name)
warehouse1.add_product(product1,10)
warehouse1.remove_product(1, 3)
print(warehouse1.items)
warehouse1.remove_product(1, 10)
print(warehouse1.check_stock(1, 5))
print(warehouse1.check_stock(1, 10))
warehouse1.show_stock()
