"""
Memento
========

Intencao:
    Capturar e restaurar o estado interno de um objeto sem expor os detalhes de
    implementacao desse estado.

Exemplo:
    Um editor de texto salva snapshots para permitir desfazer alteracoes.
"""


class EditorMemento:
    def __init__(self, content):
        self._content = content

    def get_content(self):
        return self._content


class TextEditor:
    def __init__(self):
        self.content = ""

    def write(self, text):
        self.content += text

    def save(self):
        return EditorMemento(self.content)

    def restore(self, memento):
        self.content = memento.get_content()

    def show(self):
        print(f"Texto atual: {self.content}")


class History:
    def __init__(self):
        self._states = []

    def push(self, memento):
        self._states.append(memento)

    def pop(self):
        if not self._states:
            return None
        return self._states.pop()


if __name__ == "__main__":
    editor = TextEditor()
    history = History()

    history.push(editor.save())

    editor.write("Ola")
    history.push(editor.save())

    editor.write(", mundo!")
    editor.show()

    previous_state = history.pop()
    if previous_state:
        editor.restore(previous_state)
    editor.show()

    original_state = history.pop()
    if original_state:
        editor.restore(original_state)
    editor.show()
