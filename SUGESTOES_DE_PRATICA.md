# Sugestoes de Programas para Praticar Padroes

Use estes programas como pequenos projetos de treino. A melhor forma de praticar e implementar uma primeira versao simples, sentir onde o codigo fica rigido, e entao aplicar o padrao.

## 1. Sistema de notificacoes

Crie um programa que envie mensagens por e-mail, SMS, push e WhatsApp ficticio.

Padroes para praticar:

- **Factory Method** para criar o canal correto.
- **Decorator** para adicionar log, retry ou marcacao de urgencia.
- **Strategy** para escolher politicas de envio, como imediato ou agendado.

## 2. Carrinho de compras

Crie um carrinho com produtos, cupom, frete e formas de pagamento.

Padroes para praticar:

- **Strategy** para regras de frete e desconto.
- **Facade** para finalizar pedido com estoque, pagamento e entrega.
- **Observer** para avisar e-mail, historico e analytics quando o pedido mudar.

## 3. Editor de texto simples

Crie um editor no terminal que permita escrever texto, apagar, salvar e desfazer.

Padroes para praticar:

- **Command** para cada acao do editor.
- **Memento** se quiser salvar e restaurar estados completos do texto.
- **Singleton** para uma configuracao global do editor, como tema ou idioma.

## 4. Gerenciador de tarefas

Crie tarefas com status: aberta, em progresso, pausada, concluida e cancelada.

Padroes para praticar:

- **State** para controlar transicoes de status.
- **Observer** para notificar quando uma tarefa mudar.
- **Chain of Responsibility** para aprovar tarefas de maior prioridade.

## 5. Importador de arquivos

Crie importadores ficticios para CSV, JSON e XML.

Padroes para praticar:

- **Template Method** para manter o fluxo ler, validar, transformar e salvar.
- **Factory Method** para escolher o importador pelo tipo de arquivo.
- **Adapter** para simular uma biblioteca externa com interface diferente.

## 6. Player de musica

Crie playlists, musicas, modo aleatorio e modo repetir.

Padroes para praticar:

- **Iterator** para percorrer a playlist.
- **Strategy** para modos de reproducao.
- **State** para alternar entre tocando, pausado e parado.

## 7. Simulador de banco

Crie contas, transferencias, extrato e aprovacao de transacoes.

Padroes para praticar:

- **Command** para transferencias e estornos.
- **Chain of Responsibility** para validar limite, saldo e risco.
- **Proxy** para proteger acesso ao extrato.

## 8. Sistema de arquivos em memoria

Crie arquivos e pastas em memoria, com comandos para listar e calcular tamanho.

Padroes para praticar:

- **Composite** para tratar arquivos e pastas de forma uniforme.
- **Iterator** para percorrer a arvore.
- **Visitor** se quiser adicionar operacoes como busca, impressao e compactacao.

## 9. Montador de relatorios

Crie um programa que monte relatorios com titulo, secoes, graficos e exportacao.

Padroes para praticar:

- **Builder** para montar relatorios passo a passo.
- **Abstract Factory** para temas visualmente consistentes.
- **Bridge** para separar tipo de relatorio de formato de saida.

## 10. Tela de cadastro no terminal

Crie campos de nome, e-mail, senha e um botao ficticio de envio.

Padroes para praticar:

- **Mediator** para coordenar campos e botao.
- **Observer** para reagir a mudancas nos campos.
- **Strategy** para trocar regras de validacao.

## Desafio final

Escolha tres projetos acima e implemente duas versoes:

1. Uma versao direta, sem padroes.
2. Uma versao refatorada usando padroes.

Compare as duas. Pergunte:

- Onde o codigo ficou mais facil de mudar?
- Onde o padrao pareceu exagerado?
- Que nomes de classes deixaram a intencao mais clara?

Esse contraste ensina mais do que tentar aplicar padroes logo de primeira.
