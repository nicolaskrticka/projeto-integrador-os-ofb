# Decisões do projeto

**ADR-01 · Calcular o prazo ao abrir a fila.** Uma ordem que vence hoje estará atrasada amanhã, mesmo que ninguém a edite. Por isso, a consulta compara o prazo com a data de Brasília cada vez que a tela é aberta. Se a base crescer, será preciso medir o tempo dessa consulta.

**ADR-02 · Registrar a entrega na tela que já existia.** A fila leva ao detalhe da ordem. Ali o sistema já confere quem pode entregar, pede uma observação e salva o histórico. Manter essa ação em uma única tela facilita futuras mudanças. A separação entre a tela e a regra segue a ideia apresentada por Martin Fowler em *Presentation Domain Data Layering* (2015).

**ADR-03 · Acompanhar a primeira entrega.** Depois que a contratada entrega, a ordem segue para recebimento provisório. Uma nova cobrança por correção exigiria outro prazo. Os sete dias corridos são uma escolha para a demonstração e ainda precisam ser avaliados com usuários.

## Dois problemas encontrados

| Registro | O que acontecia | Correção e conferência |
|---|---|---|
| BUG-01 | A lista e o detalhe tentavam formatar uma data vazia e falhavam. | As telas mostram “Sem prazo”. O teste test_navegacao_e_legado abre esse registro. |
| BUG-02 | Ao iniciar os testes, o sistema podia criar dados no banco usado pelo aplicativo. | Os testes usam um banco em memória. Em uma cópia nova, rodar a suíte mantém a pasta sem os_ofb.db. |
