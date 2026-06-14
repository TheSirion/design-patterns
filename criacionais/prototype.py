"""
Prototype
=========

Intencao:
    Criar novos objetos copiando um objeto existente, em vez de construir tudo
    do zero.

Exemplo:
    Um sistema de documentos permite duplicar um contrato modelo e ajustar
    apenas os dados especificos do cliente.
"""

from copy import deepcopy


class Contract:
    def __init__(self, title, clauses):
        self.title = title
        self.clauses = clauses

    def clone(self):
        return deepcopy(self)

    def add_clause(self, clause):
        self.clauses.append(clause)

    def show(self):
        print(self.title)
        for clause in self.clauses:
            print(f"- {clause}")


if __name__ == "__main__":
    standard_contract = Contract(
        "Contrato padrao",
        ["Pagamento em ate 30 dias", "Suporte por e-mail"],
    )

    customer_contract = standard_contract.clone()
    customer_contract.title = "Contrato da Cliente Ana"
    customer_contract.add_clause("Desconto de 10% no primeiro mes")

    standard_contract.show()
    print()
    customer_contract.show()
