"""
Facade
======

Intencao:
    Esconder a complexidade de um subsistema atras de uma interface simples.

Exemplo:
    Finalizar um pedido envolve estoque, pagamento e entrega. A facade oferece
    um unico metodo `place_order`.
"""


class InventoryService:
    def reserve(self, product_id):
        print(f"Estoque reservado para produto {product_id}.")


class PaymentService:
    def charge(self, customer_id, amount):
        print(f"Cliente {customer_id} cobrado em R$ {amount:.2f}.")


class ShippingService:
    def schedule(self, product_id, customer_id):
        print(f"Entrega agendada para cliente {customer_id}, produto {product_id}.")


class OrderFacade:
    def __init__(self):
        self.inventory = InventoryService()
        self.payment = PaymentService()
        self.shipping = ShippingService()

    def place_order(self, product_id, customer_id, amount):
        self.inventory.reserve(product_id)
        self.payment.charge(customer_id, amount)
        self.shipping.schedule(product_id, customer_id)
        print("Pedido finalizado.")


if __name__ == "__main__":
    orders = OrderFacade()
    orders.place_order(product_id="BOOK-123", customer_id="CUST-9", amount=79.90)
