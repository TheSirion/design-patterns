"""
Adapter
=======

Intencao:
    Fazer uma classe com interface incompatível trabalhar onde outra interface e
    esperada.

Exemplo:
    O sistema espera um metodo `pay(amount)`, mas uma biblioteca externa oferece
    `make_payment(value_in_cents)`.
"""


class PaymentProcessor:
    def pay(self, amount):
        print(f"Pagamento de R$ {amount:.2f} processado.")


class ExternalPaymentGateway:
    def make_payment(self, value_in_cents):
        print(f"Gateway externo recebeu {value_in_cents} centavos.")


class PaymentGatewayAdapter:
    def __init__(self, gateway):
        self.gateway = gateway

    def pay(self, amount):
        cents = int(amount * 100)
        self.gateway.make_payment(cents)


def checkout(payment_processor, total):
    payment_processor.pay(total)


if __name__ == "__main__":
    checkout(PaymentProcessor(), 49.90)

    external_gateway = ExternalPaymentGateway()
    adapted_gateway = PaymentGatewayAdapter(external_gateway)
    checkout(adapted_gateway, 49.90)
