"""
Abstract Factory
================

Intencao:
    Criar familias de objetos relacionados sem prender o codigo cliente as
    classes concretas.

Exemplo:
    Uma interface grafica pode ter tema claro ou escuro. Cada tema cria botoes e
    caixas de texto que combinam entre si.
"""

from abc import ABC, abstractmethod


class Button(ABC):
    @abstractmethod
    def render(self):
        pass


class TextField(ABC):
    @abstractmethod
    def render(self):
        pass


class LightButton(Button):
    def render(self):
        return "Botao claro"


class LightTextField(TextField):
    def render(self):
        return "Campo de texto claro"


class DarkButton(Button):
    def render(self):
        return "Botao escuro"


class DarkTextField(TextField):
    def render(self):
        return "Campo de texto escuro"


class ThemeFactory(ABC):
    @abstractmethod
    def create_button(self):
        pass

    @abstractmethod
    def create_text_field(self):
        pass


class LightThemeFactory(ThemeFactory):
    def create_button(self):
        return LightButton()

    def create_text_field(self):
        return LightTextField()


class DarkThemeFactory(ThemeFactory):
    def create_button(self):
        return DarkButton()

    def create_text_field(self):
        return DarkTextField()


def render_login_form(factory):
    button = factory.create_button()
    text_field = factory.create_text_field()

    print(text_field.render())
    print(button.render())


if __name__ == "__main__":
    print("Tema claro:")
    render_login_form(LightThemeFactory())

    print("\nTema escuro:")
    render_login_form(DarkThemeFactory())
