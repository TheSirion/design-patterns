"""
Strategy
========

Intencao:
    Encapsular algoritmos em classes ou funcoes intercambiaveis.

Exemplo:
    O calculo de frete muda conforme a modalidade escolhida. O carrinho nao
    precisa conter varios `if`s para cada regra.
"""

from abc import ABC, abstractmethod


class ShippingStrategy(ABC):
    @abstractmethod
    def calculate(self, distance_km, weight_kg):
        pass


class StandardShipping(ShippingStrategy):
    def calculate(self, distance_km, weight_kg):
        return 10 + distance_km * 0.5 + weight_kg * 1.2


class ExpressShipping(ShippingStrategy):
    def calculate(self, distance_km, weight_kg):
        return 25 + distance_km * 0.9 + weight_kg * 2.0


class PickupShipping(ShippingStrategy):
    def calculate(self, distance_km, weight_kg):
        return 0


class Cart:
    def __init__(self, shipping_strategy):
        self.shipping_strategy = shipping_strategy

    def estimate_shipping(self, distance_km, weight_kg):
        return self.shipping_strategy.calculate(distance_km, weight_kg)


if __name__ == "__main__":
    for strategy in [StandardShipping(), ExpressShipping(), PickupShipping()]:
        cart = Cart(strategy)
        cost = cart.estimate_shipping(distance_km=12, weight_kg=3)
        print(f"{strategy.__class__.__name__}: R$ {cost:.2f}")
