# Padrões de Projeto em Python

Este material reúne exemplos pequenos e executáveis dos padrões de projeto mais comuns. A ideia é aprender observando três coisas em cada arquivo:

1. Qual problema o padrão resolve.
2. Como as classes colaboram entre si.
3. Em que tipo de situação real ele costuma aparecer.

## Como estudar

Execute um exemplo por vez:

```bash
python3 criacionais/singleton.py
python3 criacionais/factory_method.py
python3 criacionais/abstract_factory.py
python3 criacionais/builder.py
python3 criacionais/prototype.py
python3 criacionais/object_pool.py
python3 estruturais/adapter.py
python3 estruturais/facade.py
python3 estruturais/decorator.py
python3 estruturais/proxy.py
python3 estruturais/composite.py
python3 estruturais/bridge.py
python3 estruturais/flyweight.py
python3 comportamentais/strategy.py
python3 comportamentais/observer.py
python3 comportamentais/command.py
python3 comportamentais/state.py
python3 comportamentais/template_method.py
python3 comportamentais/chain_of_responsibility.py
python3 comportamentais/iterator.py
python3 comportamentais/mediator.py
python3 comportamentais/memento.py
python3 comportamentais/interpreter.py
python3 comportamentais/visitor.py
```

Depois de rodar, abra o arquivo correspondente e leia de cima para baixo. Cada exemplo tem uma explicação no início, comentários nos pontos principais e uma demonstração no bloco `if __name__ == "__main__":`.

## Mapa mental rápido

### Criacionais

Padrões criacionais ajudam a criar objetos sem espalhar detalhes de construção pelo código.

- **Singleton**: garante uma única instância compartilhada.
- **Factory Method**: deixa subclasses ou funções especializadas decidirem qual objeto concreto criar.
- **Abstract Factory**: cria famílias de objetos relacionados sem acoplar o código às classes concretas.
- **Builder**: monta objetos complexos passo a passo.
- **Prototype**: cria objetos a partir de cópias de um objeto modelo.
- **Object Pool**: reutiliza instâncias caras de criar.

### Estruturais

Padrões estruturais ajudam a compor classes e objetos em estruturas mais flexíveis.

- **Adapter**: transforma uma interface incompatível em uma interface esperada.
- **Facade**: oferece uma interface simples para um subsistema complexo.
- **Decorator**: adiciona comportamento a um objeto sem alterar sua classe original.
- **Proxy**: controla o acesso a outro objeto.
- **Composite**: trata objetos individuais e grupos de objetos de forma uniforme.
- **Bridge**: separa uma abstração da implementação usada por ela.
- **Flyweight**: compartilha estado comum entre muitos objetos para economizar memoria.

### Comportamentais

Padrões comportamentais organizam comunicação, responsabilidades e algoritmos.

- **Strategy**: permite trocar algoritmos em tempo de execução.
- **Observer**: avisa automaticamente vários interessados quando algo muda.
- **Command**: encapsula uma ação como objeto, facilitando filas, histórico e desfazer.
- **State**: muda o comportamento de um objeto conforme seu estado interno.
- **Template Method**: define o esqueleto de um algoritmo e delega etapas para subclasses.
- **Chain of Responsibility**: passa uma solicitação por uma cadeia de possíveis tratadores.
- **Iterator**: percorre uma coleção sem expor sua estrutura interna.
- **Mediator**: centraliza a comunicação entre componentes relacionados.
- **Memento**: salva snapshots de estado para restauracao posterior.
- **Interpreter**: representa regras e expressoes como objetos interpretaveis.
- **Visitor**: adiciona novas operacoes sobre uma estrutura sem alterar suas classes.

## Dica de leitura

Não decore os nomes primeiro. Tente reconhecer a dor:

- "Tenho muitos `if`s para escolher comportamento" costuma apontar para **Strategy** ou **Factory Method**.
- "Preciso conversar com uma biblioteca que tem uma interface diferente" costuma apontar para **Adapter**.
- "Meu objeto é trabalhoso de montar" costuma apontar para **Builder**.
- "Várias partes precisam ser notificadas sobre uma mudança" costuma apontar para **Observer**.
- "Meu objeto muda muito de comportamento conforme o status" costuma apontar para **State**.
- "Preciso tratar item e grupo do mesmo jeito" costuma apontar para **Composite**.

## Projetos para praticar

Depois de estudar os exemplos isolados, veja [SUGESTOES_DE_PRATICA.md](SUGESTOES_DE_PRATICA.md). Ele traz ideias de programas pequenos para treinar os padrões em combinações mais próximas de situações reais.

Padrões são vocabulário para soluções recorrentes, não regras para usar em todo lugar.
