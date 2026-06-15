"""
Visitor
=======

Intencao:
    Separar operacoes da estrutura de objetos sobre a qual elas atuam.

Exemplo:
    Um carrinho pode receber visitantes diferentes para calcular total e gerar
    um resumo sem alterar as classes dos itens.
"""

from abc import ABC, abstractmethod


class Item(ABC):
    @abstractmethod
    def accept(self, visitor):
        pass


class Product(Item):
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def accept(self, visitor):
        return visitor.visit_product(self)


class Service(Item):
    def __init__(self, description, hourly_rate, hours):
        self.description = description
        self.hourly_rate = hourly_rate
        self.hours = hours

    def accept(self, visitor):
        return visitor.visit_service(self)


class Shipping(Item):
    def __init__(self, amount):
        self.amount = amount

    def accept(self, visitor):
        return visitor.visit_shipping(self)


class Visitor(ABC):
    @abstractmethod
    def visit_product(self, product):
        pass

    @abstractmethod
    def visit_service(self, service):
        pass

    @abstractmethod
    def visit_shipping(self, shipping):
        pass


class TotalVisitor(Visitor):
    def visit_product(self, product):
        return product.price

    def visit_service(self, service):
        return service.hourly_rate * service.hours

    def visit_shipping(self, shipping):
        return shipping.amount


class DescriptionVisitor(Visitor):
    def visit_product(self, product):
        return f"Produto: {product.name}"

    def visit_service(self, service):
        return f"Servico: {service.description} ({service.hours}h)"

    def visit_shipping(self, shipping):
        return f"Frete: R$ {shipping.amount:.2f}"


if __name__ == "__main__":
    items = [
        Product("Teclado", 250.0),
        Service("Instalacao", 80.0, 2),
        Shipping(25.0),
    ]

    total_visitor = TotalVisitor()
    description_visitor = DescriptionVisitor()

    total = sum(item.accept(total_visitor) for item in items)

    for item in items:
        print(item.accept(description_visitor))

    print(f"Total: R$ {total:.2f}")
