"""
Flyweight
=========

Intencao:
    Compartilhar estado imutavel entre muitos objetos para reduzir memoria e
    custo de criacao.

Exemplo:
    Um editor pode reutilizar estilos de texto repetidos em varios caracteres.
"""


class TextStyle:
    def __init__(self, font, size, color):
        self.font = font
        self.size = size
        self.color = color

    def describe(self):
        return f"{self.font}, {self.size}px, {self.color}"


class TextStyleFactory:
    def __init__(self):
        self._styles = {}

    def get_style(self, font, size, color):
        key = (font, size, color)
        if key not in self._styles:
            self._styles[key] = TextStyle(font, size, color)
        return self._styles[key]

    def total_styles(self):
        return len(self._styles)


class Character:
    def __init__(self, symbol, line, column, style):
        self.symbol = symbol
        self.line = line
        self.column = column
        self.style = style

    def render(self):
        print(
            f"'{self.symbol}' em ({self.line}, {self.column}) com estilo "
            f"{self.style.describe()}"
        )


if __name__ == "__main__":
    factory = TextStyleFactory()

    title_style = factory.get_style("Arial", 18, "blue")
    body_style = factory.get_style("Arial", 12, "black")
    another_title_style = factory.get_style("Arial", 18, "blue")

    characters = [
        Character("O", 1, 1, title_style),
        Character("i", 1, 2, title_style),
        Character("!", 1, 3, another_title_style),
        Character("P", 2, 1, body_style),
        Character("y", 2, 2, body_style),
    ]

    for character in characters:
        character.render()

    print(f"Estilos compartilhados: {factory.total_styles()}")
    print(f"title_style e another_title_style sao o mesmo objeto? {title_style is another_title_style}")
