"""
Observer
========

Intencao:
    Permitir que varios objetos sejam avisados automaticamente quando outro
    objeto muda de estado.

Exemplo:
    Quando o status de um pedido muda, e-mail, historico e analytics podem ser
    notificados sem o pedido conhecer detalhes desses componentes.
"""


class Order:
    def __init__(self, code):
        self.code = code
        self.status = "created"
        self.observers = []

    def attach(self, observer):
        self.observers.append(observer)

    def set_status(self, status):
        self.status = status
        self._notify()

    def _notify(self):
        for observer in self.observers:
            observer.update(self)


class EmailObserver:
    def update(self, order):
        print(f"E-mail: pedido {order.code} agora esta '{order.status}'.")


class HistoryObserver:
    def update(self, order):
        print(f"Historico: status salvo como '{order.status}'.")


class AnalyticsObserver:
    def update(self, order):
        print(f"Analytics: evento order_{order.status} registrado.")


if __name__ == "__main__":
    order = Order("ORD-42")
    order.attach(EmailObserver())
    order.attach(HistoryObserver())
    order.attach(AnalyticsObserver())

    order.set_status("paid")
    order.set_status("shipped")
