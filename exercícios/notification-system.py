from abc import ABC, abstractmethod

class Notification(ABC):
    @abstractmethod
    def send(self, message: str) -> None:
        pass

class EmailNotification(Notification):
    def send(self, message: str) -> None:
        print(f"Sending email notification: {message}")

class NotificationDecorator(Notification):
    def __init__(self, Notification) -> None:
        self.notification = Notification

    def send(self, message: str) -> None: 
        self.notification.send(message)

class SMSNotificationDecorator(NotificationDecorator):
    def send(self, message: str) -> None:
        super().send(message)
        print(f"Enviando SMS com a mensagem: {message}")

class WhatsAppNotificationDecorator(NotificationDecorator):
    def send(self, message: str) -> None:
        super().send(message)
        print(f"Enviando WhatsApp com a mensagem: {message}")

if __name__ == "__main__":
    # 1. O cliente quer APENAS E-mail
    notificacao_simples = EmailNotification()
    print("--- Fluxo 1 ---")
    notificacao_simples.send("Seu pedido foi aprovado!")

    # 2. O cliente quer E-mail + SMS
    notificacao_com_sms = SMSNotificationDecorator(notificacao_simples)
    print("\n--- Fluxo 2 ---")
    notificacao_com_sms.send("Seu pedido foi aprovado!")

    # 3. O cliente quer E-mail + SMS + WhatsApp
    notificacao_completa = WhatsAppNotificationDecorator(notificacao_com_sms)
    print("\n--- Fluxo 3 ---")
    notificacao_completa.send("Seu pedido foi aprovado!")