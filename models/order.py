class Order:
    def __init__(self, order_id, customer_id, items, total_price,
        delivery_address, status, payment_status):
        self.order_id = order_id
        self.customer_id = customer_id
        self.items = items
        self.total_price = total_price
        self.delivery_address = delivery_address
        self.status = status
        self.payment_status = payment_status
    def show_info(self):
        print(f"номер заказа: {self.order_id}")
        print(f"ID покупателя: {self.customer_id}")
        print(f"Итоговая стоимость: {self.total_price}")
        print(f"Адрес доставки: {self.delivery_address}")
        print(f"Статус заказа: {self.status}")
        print(f"Статус оплаты: {self.payment_status}")
        for item in self.items:
            product = item["product"]
            print(
            f"ваш товар: {product.name} количество: {item['quantity']} цена: {product.price} общая стоимость: {product.price * item['quantity']}"
            )
