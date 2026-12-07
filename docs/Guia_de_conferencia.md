# OS/OFB · Guia de conferência da opção A

O sistema de aula já registrava contratos, ordens, entregas, fiscalização, pagamento e auditoria. O novo menu **Fila de entregas** responde à pergunta do gestor: qual primeira entrega devo acompanhar agora? O exemplo executável está em demo.py.

## Árvore comentada do pacote

```text
Projeto_Integrador_OS_OFB_revisado.zip
├── historico.bundle                  Histórico Git recuperável, branches e tags
└── OS_OFB/
    ├── README.md                     Instalação, demonstração, testes, retomada e publicação
    ├── app.py                        Rotas, login, permissões e fluxo de estados; inclui GET /entregas
    ├── config.py                     Sessão, proteção de formulários e conexão com SQLite
    ├── models.py                     Usuário, contrato, ordem, evento do fluxo e log de auditoria
    ├── forms.py                      Entrada e validação de login, contratos, ordens e transições
    ├── entregas.py                   Regra nova: seleção, classificação e ordenação dos prazos
    ├── demo.py                       Cria três ordens fictícias em um banco separado
    ├── requirements.txt              Dependências e versões para instalar o projeto
    ├── .gitignore                    Exclusões de banco, ambiente e arquivos temporários
    ├── .coveragerc                   Define o código considerado na medição da cobertura
    ├── .github/workflows/testes.yml   Receita para executar testes e cobertura no GitHub Actions
    ├── static/
    │   └── style.css                 Estilos das telas
    ├── templates/
    │   ├── base.html                 Estrutura comum e menu com a nova fila
    │   ├── login.html                Entrada por usuário e senha
    │   ├── dashboard.html            Painel com indicadores e últimas atualizações
    │   ├── contracts.html            Listagem de contratos e acesso ao cadastro
    │   ├── form.html                 Formulário reutilizado em cadastros e edição
    │   ├── orders.html               Lista de ordens, busca e filtro por estado
    │   ├── entregas.html             Nova fila, filtro por prazo e acesso à ordem
    │   ├── order_detail.html         Detalhe, ação permitida e histórico da ordem
    │   ├── reports.html              Relatório por estado e acesso à exportação
    │   ├── audit.html                Consulta de auditoria para perfis autorizados
    │   └── error.html                Página dos erros tratados pela aplicação
    ├── tests/
    │   ├── conftest.py               Configura SQLite em memória para a suíte
    │   ├── test_app.py               Três testes da base: login, proteção e painel
    │   └── test_entregas.py          Oito casos do incremento, incluindo cinco por faixa
    └── docs/
        ├── Guia_de_conferencia.md    Este índice, o mapa de requisitos e as pendências
        ├── requisitos.md             Histórias R1–R6, prioridades MoSCoW e critérios de aceite
        ├── decisoes.md               Três decisões de arquitetura e dois defeitos corrigidos
        ├── fichas.md                 Fonte editável das dez fichas e matriz de rastreabilidade
        ├── Caderno_do_projeto.pdf    Versão para leitura das fichas, da jornada à retrospectiva
        ├── Plano_A01_A12.xlsx        Kit oficial com as 12 abas de gestão e Kanban
        ├── Defesa.pdf                Oito slides; o roteiro de 17 minutos está na Ficha 5
        ├── evidencias/
        │   ├── testes.txt            Resultado local do pytest
        │   ├── cobertura.txt         Medição de cobertura por módulo
        │   ├── http.txt              Resultado do ensaio de entrega com sessão e CSRF
        │   └── legado.txt            Resultado da leitura de uma ordem criada na versão-base
        └── modelos/
            ├── entrega.bpmn          Processo de negócio importável em editor BPMN
            ├── arquitetura.dot       Fonte editável do desenho dos componentes
            ├── arquitetura.svg       Diagrama de arquitetura pronto para abrir
            ├── dados.dot             Fonte editável do modelo de dados
            ├── dados.svg             Entidades, chaves e relacionamentos
            ├── uml.md                UML de estados e sequência em Mermaid
            └── prototipo.html        Protótipo navegável com dados fictícios
```

O banco os_ofb.db é gerado na execução normal. A demonstração usa demonstracao.db. O ambiente virtual é criado na instalação. O banco particular citado na árvore original não acompanhou os anexos.

## Mapa de requisitos

| Objetivo do usuário | Ator | História | Saída observável | Evidência |
|---|---|---|---|---|
| Encontrar a próxima cobrança | Gestor | R1 · essencial | Ordens emitidas, vencidas primeiro; datas ausentes no final | teste de faixas e ordenação |
| Agir sobre a pendência | Contratada | R2 · essencial | Entrega com observação, evento e auditoria; ordem sai da fila | teste de entrega, teste do papel gestor, ensaio HTTP |
| Separar a carga de acompanhamento | Fiscal | R3 · importante | Filtrar por vencida, próxima, futura ou sem prazo | casos por faixa, navegação e lista vazia |
| Consultar registros anteriores | Gestor | R4 · essencial | Exibição de ordem sem data, inclusive ao abrir o detalhe | teste de navegação e evidência de banco legado |
| Receber lembretes | Gestor | R5 · possível evolução | Resumo por e-mail | Backlog futuro |
| Acompanhar retrabalho | Fiscal | R6 · fora desta versão | Prazo próprio por correção | Backlog futuro |

## O que a avaliação ainda depende de verificar

1. O pacote contém commits, branches, tag e integração local. Para o GitHub, faltam o destino, o envio, PR, issues dos defeitos, execução verde do Actions e release publicada.
2. As dez fichas são uma adaptação à rubrica. O arquivo original do Caderno de Dinâmicas é necessário para conferir a correspondência de cada campo. O kit Excel oficial é um documento separado.
3. Registrar a identificação verdadeira dos integrantes e os aceites quando ocorrerem. O cronograma é uma estimativa de referência. A planilha distingue esforço orçado de horas reais ainda sem apontamento.
4. O Kanban documenta o fechamento e o burndown usa marcos Git. Apresentações anteriores e evolução semanal do quadro dependem de registros reais da turma.
5. Os slides e o roteiro apoiam a apresentação de 15 a 20 minutos. A defesa, as perguntas individuais e o aceite do professor dependem da participação do aluno.
