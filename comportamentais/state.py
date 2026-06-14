"""
State
=====

Intencao:
    Permitir que um objeto altere seu comportamento quando seu estado interno
    muda.

Exemplo:
    Uma tarefa pode se comportar de forma diferente quando esta aberta, em
    progresso ou concluida.
"""

from abc import ABC, abstractmethod


class TaskState(ABC):
    @abstractmethod
    def next(self, task):
        pass

    @abstractmethod
    def label(self):
        pass


class OpenState(TaskState):
    def next(self, task):
        task.state = InProgressState()

    def label(self):
        return "aberta"


class InProgressState(TaskState):
    def next(self, task):
        task.state = DoneState()

    def label(self):
        return "em progresso"


class DoneState(TaskState):
    def next(self, task):
        print("A tarefa ja esta concluida.")

    def label(self):
        return "concluida"


class Task:
    def __init__(self, title):
        self.title = title
        self.state = OpenState()

    def advance(self):
        self.state.next(self)

    def show(self):
        print(f"{self.title}: {self.state.label()}")


if __name__ == "__main__":
    task = Task("Estudar padroes")
    task.show()
    task.advance()
    task.show()
    task.advance()
    task.show()
    task.advance()
