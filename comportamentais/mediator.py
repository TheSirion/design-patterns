"""
Mediator
========

Intencao:
    Centralizar a comunicacao entre varios objetos para reduzir acoplamento
    direto entre eles.

Exemplo:
    Componentes de uma tela de cadastro conversam por meio de um mediador, em
    vez de chamarem uns aos outros diretamente.
"""


class SignupMediator:
    def __init__(self):
        self.email = None
        self.password = None
        self.submit_button = None

    def component_changed(self):
        can_submit = bool(self.email.value and len(self.password.value) >= 8)
        self.submit_button.enabled = can_submit


class TextInput:
    def __init__(self, mediator, name):
        self.mediator = mediator
        self.name = name
        self.value = ""

    def set_value(self, value):
        self.value = value
        print(f"{self.name}: {value}")
        self.mediator.component_changed()


class SubmitButton:
    def __init__(self):
        self.enabled = False

    def show(self):
        status = "habilitado" if self.enabled else "desabilitado"
        print(f"Botao de cadastro {status}")


if __name__ == "__main__":
    mediator = SignupMediator()
    mediator.email = TextInput(mediator, "E-mail")
    mediator.password = TextInput(mediator, "Senha")
    mediator.submit_button = SubmitButton()

    mediator.email.set_value("ana@example.com")
    mediator.submit_button.show()

    mediator.password.set_value("12345678")
    mediator.submit_button.show()
