"""
Singleton
=========

Intencao:
    Garantir que uma classe tenha apenas uma instancia e oferecer um ponto global
    de acesso a ela.

Quando usar:
    - Configuracoes carregadas uma unica vez.
    - Registro central de logs.
    - Um recurso compartilhado que realmente deve ser unico.

Cuidado:
    Singleton pode esconder dependencias globais e dificultar testes. Use apenas
    quando a unicidade fizer parte da regra do problema.
"""


class AppConfig:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.settings = {}
        return cls._instance

    def set(self, key, value):
        self.settings[key] = value

    def get(self, key):
        return self.settings.get(key)


if __name__ == "__main__":
    config_a = AppConfig()
    config_b = AppConfig()

    config_a.set("theme", "dark")

    print(config_a is config_b)
    print(config_b.get("theme"))
