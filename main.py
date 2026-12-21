from models.cart import Cart
from models.product import Product
from models.customer import Customer
from models.warehouse import Warehouse
from services.order_service import OrderService
customer1 = Customer(1, "Амир", "+79991234567")
product1 = Product(
    1,
    "Ноутбук",
    75000,
    "Игровой ноутбук",
    "Электроника"
)
cart = Cart(customer_id=customer1.customer_id)
cart.add_item(product1, 1)
warehouse1 = Warehouse(1, "Главный склад")
warehouse1.add_product(product1, 10)
order_service = OrderService()
order = order_service.create_order(
    customer1,
    cart,
    warehouse1,
    "Москва, улица Ленина, 10"
)
if order:
    order.show_info()
    print("\nОстатки на складе:")
    warehouse1.show_stock()
