"""
Chain of Responsibility
=======================

Intencao:
    Passar uma solicitacao por uma cadeia de objetos ate que algum deles consiga
    trata-la.

Exemplo:
    Um fluxo de aprovacao decide quem pode aprovar uma despesa conforme o valor.
"""


class Approver:
    def __init__(self, name, limit):
        self.name = name
        self.limit = limit
        self.next_approver = None

    def set_next(self, approver):
        self.next_approver = approver
        return approver

    def approve(self, amount):
        if amount <= self.limit:
            print(f"{self.name} aprovou R$ {amount:.2f}")
            return

        if self.next_approver:
            self.next_approver.approve(amount)
            return

        print(f"Ninguem pode aprovar R$ {amount:.2f}")


if __name__ == "__main__":
    coordinator = Approver("Coordenacao", 500)
    manager = Approver("Gerencia", 5000)
    director = Approver("Diretoria", 50000)

    coordinator.set_next(manager).set_next(director)

    coordinator.approve(250)
    coordinator.approve(3200)
    coordinator.approve(70000)
