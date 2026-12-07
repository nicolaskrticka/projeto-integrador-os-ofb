# OS/OFB · Fila de entregas

CEUB · Engenharia de Software · Turma B · 2026/2 · Opção A

As dez fichas seguem os assuntos da rubrica. A planilha usa o kit oficial da disciplina. O modelo original das fichas ainda precisa ser conferido.

## Ficha 1 · Do problema ao teste

| Etapa | O que foi feito | Onde conferir |
|---|---|---|
| U1 | Identificar por que uma ordem vencida podia ficar de fora do painel. | Painel da versão base-aula |
| U2 | Desenhar o caminho entre a emissão e a primeira entrega. | modelos/entrega.bpmn |
| U3 | Escolher quatro requisitos para esta versão. | requisitos.md |
| U4 | Desenhar a tela e conferir onde o banco guarda prazo e estado. | modelos/prototipo.html e modelos/dados.svg |
| U5 | Criar a consulta, a tela e o link para cada ordem. | entregas.py e commit 5f57a4a |
| U6 | Testar os limites de data e registrar uma entrega. | evidencias/ |
| U7 | Preparar instruções para outra pessoa abrir e demonstrar o sistema. | README.md |

## Ficha 2 · Quem usa a fila

O gestor emite a ordem e acompanha o prazo. A contratada abre a ordem e registra a primeira entrega. O fiscal técnico então confere o que chegou. O diagrama BPMN mostra esse caminho. A fila usa a data que o gestor já informou ao emitir a ordem.

## Ficha 3 · Como conferir cada requisito

| Requisito | Onde foi feito | Teste |
|---|---|---|
| R1 · Ordenar por prazo | entregas.py | test_faixas_e_ordem |
| R2 · Registrar a entrega com o perfil certo | Detalhe da ordem e ação entregar | test_entrega_com_auditoria e test_gestor_consulta_sem_entregar |
| R3 · Filtrar uma faixa | Tela da fila | test_faixas_e_ordem e test_navegacao_e_legado |
| R4 · Abrir ordens antigas sem data | Fila, lista e detalhe | test_navegacao_e_legado |

## Ficha 4 · Como a tela funciona

Quando a pessoa abre a fila, o Flask verifica o login. A consulta busca no SQLite as ordens emitidas e seus contratos. O HTML mostra o resultado. Se uma ordem vence hoje, ela aparece entre as próximas. Se continuar pendente amanhã, aparecerá entre as vencidas.

## Ficha 5 · Roteiro da apresentação

| Tempo | O que mostrar |
|---|---|
| 0–2 min | Abrir o painel original e explicar como uma ordem vencida pode passar despercebida. |
| 2–5 min | Mostrar no BPMN quem emite, quem entrega e quem confere. |
| 5–7 min | Abrir o modelo de dados e apontar o prazo já existente. |
| 7–11 min | Entrar como contratada, filtrar as vencidas, entregar DEMO-01 e voltar à fila. |
| 11–13 min | Mostrar o resultado dos testes e o caso da ordem sem data. |
| 13–15 min | Mostrar o cronograma, um risco e o Kanban. |
| 15–17 min | Explicar como repetir a demonstração e o que falta validar. |

## Ficha 6 · Perguntas da defesa

**Por que calcular a urgência na hora?** Uma ordem pode vencer de um dia para o outro. A data guardada no banco já permite descobrir a faixa correta.

**Por que uma ordem em correção fica fora da fila?** A contratada já fez a primeira entrega. Uma correção precisa de um novo prazo.

**Como saber se a tela economiza tempo?** Os testes verificam se ela funciona. Para medir o ganho, seria preciso pedir a gestores que encontrem a mesma ordem nas duas telas e comparar o tempo e os acertos.

## Ficha 7 · Resultados dos testes

Na verificação local, os 11 testes passaram. Eles executaram 204 das 228 instruções medidas (89%). Em outro ensaio, com o servidor ligado, a contratada abriu DEMO-01 e registrou a entrega. A fila passou de três ordens para duas. Os resultados estão na pasta evidencias.

## Ficha 8 · Como outra pessoa pode continuar

O README explica a instalação no Windows. Para demonstrar, execute demo.py e entre com a conta de contratada. Esse cenário usa demonstracao.db. Para recomeçar, pare o servidor, renomeie esse banco e abra a demonstração de novo. Para usar o sistema normal, execute app.py. Antes de mudar a versão, faça uma cópia do banco com o servidor parado.

## Ficha 9 · Planejamento e acompanhamento

A planilha prevê oito dias úteis. O caminho crítico passa por requisitos (2 dias), projeto (1), construção (3), testes (1) e revisão do pacote (1). A documentação tem dois dias de folga. Esses tempos são estimativas. O Kanban mostra as tarefas, e a aba A07 identifica quem acompanha cada risco.

O burndown conta quantos requisitos ainda faltavam aceitar. Eram quatro ao definir o escopo (efa32be), quatro após escrever o código (5f57a4a) e zero após os testes (ea6d49d).

## Ficha 10 · O que ficou da experiência

Um detalhe importante apareceu nos testes: o cadastro novo exige uma data, mas uma ordem antiga pode estar sem prazo. A correção permite abrir essa ordem nas três telas. Os quatro requisitos passaram na verificação local. A publicação no GitHub e o aceite do professor ficam pendentes até acontecerem.

## Referências

Ian Sommerville. *Engenharia de software*, 10ª ed., 2018, capítulos 22–25 (gestão). Martin Fowler. *Presentation Domain Data Layering*, 2015 (organização do código). OMG. *Business Process Model and Notation*, versão 2.0.2 (processo). CEUB. *Projeto Integrador – Ciclo 2*, 2026/2 (rubrica da disciplina).
