"""
Factory Method
==============

Intencao:
    Centralizar a criacao de objetos e deixar o codigo cliente depender de uma
    interface comum, nao de classes concretas.

Exemplo:
    Um sistema de notificacoes precisa enviar mensagens por e-mail, SMS ou push.
    O codigo que dispara a notificacao nao precisa saber como cada canal e criado.
"""

from abc import ABC, abstractmethod


class Notifier(ABC):
    @abstractmethod
    def send(self, message):
        pass


class EmailNotifier(Notifier):
    def send(self, message):
        print(f"E-mail enviado: {message}")


class SmsNotifier(Notifier):
    def send(self, message):
        print(f"SMS enviado: {message}")


class PushNotifier(Notifier):
    def send(self, message):
        print(f"Push enviado: {message}")


def create_notifier(channel):
    """Factory Method: escolhe qual produto concreto criar."""
    if channel == "email":
        return EmailNotifier()
    if channel == "sms":
        return SmsNotifier()
    if channel == "push":
        return PushNotifier()
    raise ValueError(f"Canal desconhecido: {channel}")


def notify_user(channel, message):
    notifier = create_notifier(channel)
    notifier.send(message)


if __name__ == "__main__":
    notify_user("email", "Seu pedido foi aprovado.")
    notify_user("sms", "Seu motorista chegou.")
    notify_user("push", "Voce recebeu uma nova mensagem.")
