"""
Command
=======

Intencao:
    Transformar uma acao em objeto. Isso permite enfileirar, registrar, repetir
    ou desfazer operacoes.

Exemplo:
    Um editor de texto executa comandos e guarda historico para desfazer.
"""

from abc import ABC, abstractmethod


class TextEditor:
    def __init__(self):
        self.text = ""

    def append(self, value):
        self.text += value

    def delete_last(self, count):
        removed = self.text[-count:]
        self.text = self.text[:-count]
        return removed


class Command(ABC):
    @abstractmethod
    def execute(self):
        pass

    @abstractmethod
    def undo(self):
        pass


class AppendTextCommand(Command):
    def __init__(self, editor, value):
        self.editor = editor
        self.value = value

    def execute(self):
        self.editor.append(self.value)

    def undo(self):
        self.editor.delete_last(len(self.value))


class EditorInvoker:
    def __init__(self):
        self.history = []

    def run(self, command):
        command.execute()
        self.history.append(command)

    def undo_last(self):
        if not self.history:
            return
        command = self.history.pop()
        command.undo()


if __name__ == "__main__":
    editor = TextEditor()
    invoker = EditorInvoker()

    invoker.run(AppendTextCommand(editor, "Ola"))
    invoker.run(AppendTextCommand(editor, ", mundo!"))
    print(editor.text)

    invoker.undo_last()
    print(editor.text)
