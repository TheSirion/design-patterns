"""
Proxy
=====

Intencao:
    Controlar o acesso a outro objeto, adicionando verificacao, cache, lazy load
    ou permissao sem mudar o objeto real.

Exemplo:
    Um proxy protege um relatorio caro, permitindo acesso apenas para usuarios
    autorizados.
"""


class FinancialReport:
    def generate(self):
        print("Gerando relatorio financeiro completo...")
        return "Receita: R$ 120.000 | Custos: R$ 75.000"


class ProtectedReportProxy:
    def __init__(self, user_role):
        self.user_role = user_role
        self.report = FinancialReport()

    def generate(self):
        if self.user_role != "admin":
            return "Acesso negado"
        return self.report.generate()


if __name__ == "__main__":
    guest_report = ProtectedReportProxy(user_role="guest")
    print(guest_report.generate())

    admin_report = ProtectedReportProxy(user_role="admin")
    print(admin_report.generate())
