"""
Interpreter
===========

Intencao:
    Representar uma gramatica simples como objetos e interpretar expressoes a
    partir dessa estrutura.

Exemplo:
    Uma regra de permissao pode ser montada com expressoes como AND, OR e NOT.
"""

from abc import ABC, abstractmethod


class Expression(ABC):
    @abstractmethod
    def interpret(self, context):
        pass


class Variable(Expression):
    def __init__(self, name):
        self.name = name

    def interpret(self, context):
        return context.get(self.name, False)


class And(Expression):
    def __init__(self, left, right):
        self.left = left
        self.right = right

    def interpret(self, context):
        return self.left.interpret(context) and self.right.interpret(context)


class Or(Expression):
    def __init__(self, left, right):
        self.left = left
        self.right = right

    def interpret(self, context):
        return self.left.interpret(context) or self.right.interpret(context)


class Not(Expression):
    def __init__(self, expression):
        self.expression = expression

    def interpret(self, context):
        return not self.expression.interpret(context)


if __name__ == "__main__":
    is_admin = Variable("is_admin")
    is_support = Variable("is_support")
    is_blocked = Variable("is_blocked")

    can_access_panel = And(Or(is_admin, is_support), Not(is_blocked))

    alice = {"is_admin": True, "is_support": False, "is_blocked": False}
    bruno = {"is_admin": False, "is_support": True, "is_blocked": True}
    carla = {"is_admin": False, "is_support": True, "is_blocked": False}

    print(f"Alice pode acessar? {can_access_panel.interpret(alice)}")
    print(f"Bruno pode acessar? {can_access_panel.interpret(bruno)}")
    print(f"Carla pode acessar? {can_access_panel.interpret(carla)}")
