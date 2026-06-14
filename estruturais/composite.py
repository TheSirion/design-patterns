"""
Composite
=========

Intencao:
    Tratar objetos individuais e grupos de objetos da mesma forma.

Exemplo:
    Um sistema de arquivos permite calcular o tamanho de arquivos e pastas com o
    mesmo metodo `size`.
"""


class File:
    def __init__(self, name, size_kb):
        self.name = name
        self.size_kb = size_kb

    def size(self):
        return self.size_kb

    def show(self, indent=0):
        print(" " * indent + f"{self.name} ({self.size()} KB)")


class Folder:
    def __init__(self, name):
        self.name = name
        self.children = []

    def add(self, item):
        self.children.append(item)

    def size(self):
        return sum(child.size() for child in self.children)

    def show(self, indent=0):
        print(" " * indent + f"{self.name}/ ({self.size()} KB)")
        for child in self.children:
            child.show(indent + 2)


if __name__ == "__main__":
    project = Folder("projeto")
    project.add(File("README.md", 4))

    src = Folder("src")
    src.add(File("main.py", 12))
    src.add(File("models.py", 8))

    project.add(src)
    project.show()
