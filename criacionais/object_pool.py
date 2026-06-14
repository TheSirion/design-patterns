"""
Object Pool
===========

Intencao:
    Reutilizar objetos caros de criar, mantendo um conjunto limitado de
    instancias disponiveis.

Exemplo:
    Um pool de conexoes evita criar uma nova conexao com o banco a cada consulta.
"""


class DatabaseConnection:
    def __init__(self, number):
        self.number = number

    def query(self, sql):
        print(f"Conexao {self.number}: executando '{sql}'")


class ConnectionPool:
    def __init__(self, size):
        self.available = [DatabaseConnection(i + 1) for i in range(size)]
        self.in_use = []

    def acquire(self):
        if not self.available:
            raise RuntimeError("Nenhuma conexao disponivel")

        connection = self.available.pop()
        self.in_use.append(connection)
        return connection

    def release(self, connection):
        self.in_use.remove(connection)
        self.available.append(connection)


if __name__ == "__main__":
    pool = ConnectionPool(size=2)

    connection = pool.acquire()
    connection.query("SELECT * FROM users")
    pool.release(connection)

    reused_connection = pool.acquire()
    reused_connection.query("SELECT * FROM orders")
