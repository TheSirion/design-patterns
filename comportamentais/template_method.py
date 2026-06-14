"""
Template Method
===============

Intencao:
    Definir o esqueleto de um algoritmo em uma classe base e deixar subclasses
    preencherem etapas especificas.

Exemplo:
    Importadores de arquivos seguem os mesmos passos gerais: ler, validar,
    transformar e salvar.
"""

from abc import ABC, abstractmethod


class DataImporter(ABC):
    def import_data(self, source):
        raw_data = self.read(source)
        self.validate(raw_data)
        rows = self.transform(raw_data)
        self.save(rows)

    @abstractmethod
    def read(self, source):
        pass

    def validate(self, raw_data):
        if not raw_data:
            raise ValueError("Arquivo vazio")

    @abstractmethod
    def transform(self, raw_data):
        pass

    def save(self, rows):
        print(f"Salvando {len(rows)} registros")


class CsvImporter(DataImporter):
    def read(self, source):
        print(f"Lendo CSV de {source}")
        return "ana,30\nbruno,25"

    def transform(self, raw_data):
        return [line.split(",") for line in raw_data.splitlines()]


if __name__ == "__main__":
    importer = CsvImporter()
    importer.import_data("clientes.csv")
