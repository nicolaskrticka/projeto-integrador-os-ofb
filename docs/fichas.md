# Caderno de dinâmicas · Opção A
CEUB · Ciência da Computação · Engenharia de Software · Turma B · 2026/2

Adaptação ao PDF de avaliação. O plano de gestão utiliza o Kit de Artefatos v2.0 fornecido pela disciplina. A estrutura das Fichas 1–10 e os títulos U1–U7 foram reconstituídos a partir da rubrica; o modelo do Caderno de Dinâmicas não acompanhou o kit. As iterações organizam os resultados desta execução. Datas de apresentações anteriores, entrevistas, assinaturas e homologações externas não foram informadas.

## Ficha 1 · Linha do tempo da jornada

| Unidade | Decisão e artefato | Como alimenta a próxima etapa |
|---|---|---|
| U1 · Diagnóstico | A lista ordenava por atualização; leitura da base no primeiro commit. | A pergunta “qual entrega cobrar primeiro?” delimita o processo. |
| U2 · Processo | BPMN em modelos/entrega.bpmn. A espera volta à consulta. | A primeira entrega delimita a população da fila. |
| U3 · Requisitos | Quatro histórias selecionadas em requisitos.md. | Datas-limite e papeis orientam o protótipo. |
| U4 · Projeto | Protótipo HTML, UML, dados e decisões técnicas. | Rota de leitura reutiliza o detalhe que recebe a entrega. |
| U5 · Construção | Incremento em 5f57a4a. | Os critérios viram casos com datas concretas. |
| U6 · Qualidade | Suíte em ea6d49d e verificação HTTP com CSRF. | Resultados compõem o aceite técnico. |
| U7 · Sustentação | README, pacote, plano e tag v1.1.0. | Outra pessoa consegue restaurar a versão e repetir a demonstração. |

## Ficha 2 · Processo e priorização

Antes, o gestor procurava manualmente a ordem na listagem ou no painel. Agora, abre a fila, filtra vencidas e consulta o detalhe. A contratada registra a entrega com evidência. O fiscal técnico acompanha o recebimento provisório. O BPMN modela o caminho de uma ordem e a repetição da consulta enquanto o objeto está pendente. O software só registra a espera indiretamente pelo estado atual.

A priorização MoSCoW está em requisitos.md. R1, R2 e R4 são essenciais à operação com a base existente. R3 reduz o esforço de triagem. E-mail e prazos de correção dependem de novos dados. Os arquivos BPMN, HTML e XLSX são editáveis e permitem revisar as decisões sem uma conta nos serviços usados em aula.

## Ficha 3 · Matriz de rastreabilidade

| História | Regra | Implementação | Evidência de aceitação |
|---|---|---|---|
| R1 | Ordenar por data crescente, nulo ao fim, desempate pelo número | consultar_entregas e tabela no template | test_faixas_e_ordem[todas] e cenários por faixa |
| R2 | A entrega ocorre no detalhe com papel autorizado | order_detail, transition e WorkflowEvent | test_entrega_com_auditoria e test_gestor_consulta_sem_entregar |
| R3 | Filtrar quatro faixas; seleção vazia tem mensagem | rota entregas e campo faixa | test_navegacao_e_legado e test_entrega_com_auditoria |
| R4 | Ler ordens antigas e nulas | CASE, orders.html e order_detail.html | test_navegacao_e_legado |

## Ficha 4 · Arquitetura e decisões

O navegador solicita GET /entregas. Flask exige sessão e valida a faixa. A consulta traz a ordem e o contrato; Jinja apresenta a tabela. O detalhe e a transição herdados permitem agir. O SQLite permanece com cinco entidades, sem migração de esquema. Abrir modelos/arquitetura.svg, modelos/dados.svg e modelos/uml.md. As alternativas, consequências e limitações estão em decisoes.md, ADR-01 a ADR-03.

## Ficha 5 · Roteiro de defesa de 17 minutos

| Minutos | Mostrar | Pergunta que a fala responde |
|---|---|---|
| 0–2 | Painel original e exemplo de ordem vencida | Como o usuário identificava a próxima cobrança? |
| 2–5 | BPMN e requisitos R1–R4 | Quando a ordem entra e sai da fila? |
| 5–7 | Modelo de dados e ADR-01 | Por que o cálculo dispensa migração? |
| 7–11 | Executar demo.py, entrar como contratada, filtrar Vencidas, registrar entrega e retornar | Como a evidência acompanha a mudança de estado? |
| 11–13 | Suíte, relatório de cobertura e BUG-01 | Qual erro os testes impedem de voltar? |
| 13–15 | Plano A04, A07, A09 e Kanban | Onde estão o caminho crítico e o bloqueio de publicação? |
| 15–17 | Tag, retomada e próximos passos | O que foi aceito localmente e quem pode homologar? |

## Ficha 6 · Arguição individual

**Por que não atualizar a urgência todas as noites?** A data já está no banco. Calcular na leitura elimina a divergência entre uma coluna derivada e o prazo original. O custo de consulta merece medição se a base crescer. Mostrar o CASE em entregas.py e o ADR-01.

**Uma OS em correção vencida entra?** Ela já teve sua primeira entrega. Cobrar uma correção requer uma data própria, conforme ADR-03. Mostrar o caso C1 da suíte.

**Por que BPMN e UML aparecem juntos?** A especificação BPMN da OMG organiza atividades, decisões e eventos do processo. A UML de estados mostra a mudança interna de emitida para recebimento_provisorio. Já o diagrama de sequência identifica os componentes que participam do registro.

**Como provar o benefício?** O ensaio técnico comprova seleção e ordenação. Para medir ganho de tempo, propor aos gestores as mesmas tarefas de localização na tela original e na nova, alternar a ordem das telas e comparar tempo e acertos. Essa medição com pessoas está pendente.

**O que diz 89%?** Linhas executáveis cobertas no conjunto de cinco módulos Python. O indicador não mede todos os caminhos, desempenho, usabilidade ou concorrência. A suíte também verifica valores, estados e contagem de eventos.

## Ficha 7 · Construção e qualidade

Ambiente Python 3.12, dependências em requirements.txt, histórico Git e workflow em .github/workflows/testes.yml. O relatório registra 11 casos aprovados e 204 de 228 instruções cobertas, incluindo as 12 do módulo entregas.py. O teste HTTP separado mantém CSRF ativo. O formulário usado para a ação entregar é o da aplicação. Veja evidencias/ e o registro BUG-01/02 em decisoes.md.

## Ficha 8 · Retomada

Clonar o bundle conforme o README, criar o ambiente virtual e rodar a suíte. Iniciar demo.py em uma cópia nova, conferir três ordens e entregar DEMO-01. Para o ambiente normal, usar app.py. Antes de trocar de versão, encerrar o servidor e fazer cópia do arquivo SQLite usado. Restaurar a cópia em diretório separado e apontar DATABASE_URL para ela. Verificar quantitativos e uma ordem conhecida antes de retomar o uso.

## Ficha 9 · Gestão e indicadores

O kit oficial reúne TAP, partes interessadas, EAP, cronograma, estimativas PERT, RACI, riscos, comunicação, valor agregado, mudanças, aceite e lições aprendidas. A04 estima oito dias úteis de referência, com dois dias de folga para a documentação. A09 usa horas orçadas por marco. O índice de custo aguarda apontamento real. A abordagem segue Sommerville, Engenharia de software, 10ª edição, capítulos 22, 23 e 25.

| Marco do burndown funcional | Histórias aceitas no marco | Restam |
|---|---|---|
| efa32be · escopo aprovado tecnicamente | 0 | 4 |
| 5f57a4a · implementação aguardando verificação | 0 | 4 |
| ea6d49d · suíte verde | 4 | 0 |

Publicação e defesa continuam como cartões externos ao burndown funcional. A aba Kanban mostra a situação no fechamento.

## Ficha 10 · Encerramento e lições aprendidas

Aceite técnico local de R1–R4 apoiado na suíte e no ensaio HTTP. Versão local v1.1.0. O aceite acadêmico cabe ao professor após a defesa. A publicação no GitHub, o resultado de Actions e o número do PR devem ser acrescentados após execução real.

Uma data existente revelou valor sem nova tabela. A presença de um campo obrigatório no formulário não garante a integridade de registros antigos. Para o próximo ciclo, validar a janela de sete dias com usuários e medir o tempo de triagem. O primeiro passo para lembretes por e-mail seria levantar destinatários e frequência.

## Referências para a defesa

- Ian Sommerville. *Engenharia de software*. 10. ed. Pearson, 2018. Parte 4, capítulos 22–25, conforme o mapa de leitura do kit oficial.
- Object Management Group. *Business Process Model and Notation*, versão 2.0.2. https://www.omg.org/spec/BPMN/2.0.2/
- Martin Fowler. *Presentation Domain Data Layering*, 2015. https://martinfowler.com/bliki/PresentationDomainDataLayering.html
- CEUB. *Projeto Integrador – Ciclo 2. Método de Avaliação*, Engenharia de Software, turma B, 2026/2, pp. 1–4. Enunciado e base OS/OFB fornecidos para este trabalho.
