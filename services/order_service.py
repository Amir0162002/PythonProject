from models.order import Order
class OrderService:
    def __init__(self):
        self.next_order_id = 1
    def create_order(self, customer, cart, warehouse, delivery_address):
        # Проверяем, что корзина не пустая
        if not cart.items:
            print("Корзина пуста")
            return None
        # Проверяем наличие всех товаров на складе
        for item in cart.items:
            product = item["product"]
            quantity = item["quantity"]
            if not warehouse.check_stock(product.product_id, quantity):
                print(f"Недостаточно товара: {product.name}")
                return None
        # Списываем товары со склада
        removed_items = []
        for item in cart.items:
            product = item["product"]
            quantity = item["quantity"]
            if warehouse.remove_product(product.product_id, quantity):
                removed_items.append(item)
            else:
                # Возвращаем ранее списанные товары
                for removed in removed_items:
                    warehouse.return_product(
                        removed["product"].product_id,
                        removed["quantity"]
                    )
                print("Не удалось оформить заказ")
                return None
        # Подготавливаем список товаров для заказа
        order_items = [
            {
                "product": item["product"],
                "quantity": item["quantity"]
            }
            for item in cart.items
        ]
        # Создаём заказ
        order = Order(
            self.next_order_id,
            customer.customer_id,
            order_items,
            cart.calculate_total(),
            delivery_address,
            "оформлен",
            "не оплачен"
        )
        self.next_order_id += 1
        cart.clear_cart()
        return order