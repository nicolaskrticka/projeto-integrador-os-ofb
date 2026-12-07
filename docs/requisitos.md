# Da emissão à primeira entrega

**Problema observado no código-base.** O painel mostra as oito últimas atualizações. A consulta de ordens filtra por texto e estado, mas a data de atualização decide a posição na lista. Uma OS antiga e vencida pode ficar abaixo de uma OFB recém-emitida. Esta hipótese vem da leitura do código e foi verificada com dados sintéticos. O impacto em usuários reais ainda precisa de validação.

**Objetivo do incremento 1.1.0.** Identificar a próxima entrega a cobrar em uma única consulta. A unidade de análise é a primeira entrega de uma ordem emitida. A data original não representa um prazo de correção nem de pagamento. A fila atende aos perfis autenticados que já consultam o cadastro global no laboratório.

| ID e prioridade | História de usuário | Critério observável |
|---|---|---|
| R1 · Must | Como gestor, quero ver entregas pendentes por urgência para decidir a próxima cobrança. | Somente emitidas. Antes de hoje = vencida. De hoje até D+7 inclusive = próxima. Depois = futura. Sem data = sem prazo. Ordem por prazo, nulos no fim, número como desempate. |
| R2 · Must | Como contratada, quero abrir a ordem da fila e registrar a entrega. | O link abre o detalhe original. Uma entrega válida gera evento e auditoria e remove a ordem da fila. Perfil sem atribuição não registra entrega. |
| R3 · Should | Como fiscal, quero restringir a consulta por faixa para preparar o acompanhamento. | Filtro por cada faixa ou todas, estado vazio explícito, valores desconhecidos rejeitados. |
| R4 · Must | Como gestor, quero consultar ordens anteriores à atualização. | Banco com o esquema fornecido abre sem migração. Prazo nulo é legível na fila, lista e detalhe. |
| R5 · Could | Como gestor, quero receber um resumo por e-mail. | Futuro. Exigiria destinatários, frequência e confirmação de entrega. |
| R6 · Won’t nesta versão | Como fiscal, quero controlar o prazo de cada correção. | Depende de nova data pactuada por ciclo de correção. |

Modelo incremental: manter o fluxo existente, entregar uma consulta vertical e demonstrá-la com uma transição real. O recorte reduz a quantidade de mudanças no banco e permite testar o valor do incremento separadamente.
