from models.cart import Cart
from models.product import Product
from models.customer import Customer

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