"""
Decorator
=========

Intencao:
    Adicionar responsabilidades a um objeto dinamicamente, sem alterar a classe
    original.

Exemplo:
    Uma notificacao simples pode ganhar log e retry em volta do comportamento
    original.
"""


class Notifier:
    def send(self, message):
        print(f"Enviando: {message}")


class NotifierDecorator:
    def __init__(self, wrapped):
        self.wrapped = wrapped

    def send(self, message):
        self.wrapped.send(message)


class LoggingNotifier(NotifierDecorator):
    def send(self, message):
        print("[log] Preparando envio")
        self.wrapped.send(message)
        print("[log] Envio concluido")


class UrgentNotifier(NotifierDecorator):
    def send(self, message):
        self.wrapped.send(f"URGENTE: {message}")


if __name__ == "__main__":
    notifier = Notifier()
    notifier.send("Backup finalizado.")

    print()

    decorated = LoggingNotifier(UrgentNotifier(Notifier()))
    decorated.send("Servidor fora do ar.")
