# Onde encontrar cada parte do trabalho

Para apresentar, abra **Defesa.pdf**. Para estudar, leia **Caderno_do_projeto.pdf**. O plano da disciplina está em **Plano_A01_A12.xlsx**. Para ligar o sistema no Windows, siga o **README.md** na pasta OS_OFB.

## Árvore comentada do pacote

```text
OS_OFB_preto_e_branco.zip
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

## O que conferir antes da entrega

Veja as regras e prioridades em requisitos.md e os testes de cada regra na Ficha 3. Confira os nomes da equipe e o formato das fichas com a disciplina. Depois de publicar, registre os links do repositório, do pull request, dos testes e da release. O aceite acadêmico cabe ao professor após a defesa.
