# Registro de decisões e defeitos

## ADR-01 · Consultar o prazo no momento da leitura — aceita

O estado emitida e due_date já persistem em ServiceOrder. Uma coluna de urgência exigiria atualização à meia-noite, inclusive quando ninguém edita a ordem. A consulta calcula a faixa em um CASE SQL usando uma única data civil de Brasília. Filtro e apresentação usam a mesma expressão. O custo é recalcular a classificação a cada consulta. Uma evolução para base volumosa deve medir latência e plano de execução antes de introduzir paginação ou índice composto.

## ADR-02 · Reaproveitar a transição entregar — aceita

A consulta leva ao detalhe. A rota já verifica o papel e a observação, altera o estado e grava evento e auditoria na mesma transação. Duplicar o comando na nova tela criaria dois pontos de manutenção. A separação entre apresentação e lógica segue Martin Fowler, *Presentation Domain Data Layering* (2015). Aqui, apresentar e registrar são responsabilidades diferentes.

## ADR-03 · Primeira entrega e calendário — aceita para o laboratório

O objeto deixa a fila em recebimento_provisorio. O caso demanda_correcao precisaria de vencimento próprio para entrar em uma fila de retrabalho. Hoje e o sétimo dia contam como próximos. Sete dias corridos são uma decisão de produto para a demonstração. A equipe deve validar a janela e o escopo de visibilidade com os responsáveis antes de usar dados reais.

## Registro local de issues

| ID | Constatação na base | Correção | Verificação |
|---|---|---|---|
| BUG-01 | O modelo admite prazo nulo. Lista e detalhe chamavam strftime diretamente e falhavam ao exibir tal registro. | Texto “Sem prazo” nas telas e grupo próprio na consulta. | test_navegacao_e_legado |
| BUG-02 | A suíte importava app sem isolar o banco. O seed executado na importação podia criar registros no arquivo de uso local. | conftest define um banco em memória antes da importação. | Rodar o pytest em cópia limpa sem os_ofb.db e conferir que ele continua ausente. |

As entradas são registros versionados locais. A abertura de issues no GitHub depende do acesso ao repositório remoto.
