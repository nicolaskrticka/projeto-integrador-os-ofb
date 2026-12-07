# O que a fila precisa fazer

O painel da aula mostra as oito ordens atualizadas por último. Uma ordem vencida há dias pode ficar fora dessa lista. A proposta é dar ao gestor uma tela para decidir qual entrega cobrar primeiro.

| Item e prioridade (MoSCoW) | Quem precisa e para quê | Como conferir |
|---|---|---|
| R1 · Must | O gestor quer ver as entregas em ordem de prazo. | Só entram ordens emitidas. Ontem já venceu. Hoje até o 7º dia entram na mesma faixa. Do 8º dia em diante, a entrega é futura. Sem data fica no fim. Em caso de empate, vale o número da ordem. |
| R2 · Must | A contratada quer abrir a ordem e registrar a entrega. | Depois do registro com observação, a ordem sai da fila. O histórico mostra a entrega e a auditoria registra a mudança. O gestor pode consultar. |
| R3 · Should | O fiscal quer consultar uma faixa de cada vez. | Cada filtro mostra as ordens daquela faixa. Se não houver nenhuma, aparece uma mensagem. O sistema rejeita filtros inválidos. |
| R4 · Must | O gestor precisa abrir ordens antigas. | Uma ordem sem data aparece como “Sem prazo” na fila, na lista e no detalhe. |
| R5 · Could | O gestor gostaria de receber lembretes por e-mail. | Ideia para uma próxima versão. Falta definir quem recebe e com que frequência. |
| R6 · Won’t nesta versão | O fiscal gostaria de acompanhar o prazo de correção. | Esse prazo precisa ser combinado a cada correção. |

A evolução foi feita em uma etapa pequena. O sistema já sabia registrar entregas. A mudança foi usar os dados existentes para encontrá-las por prazo.
