# UML · estados e sequência

O diagrama de estados recorta o primeiro recebimento e a volta para correção. Os demais estados estão na tabela TRANSITIONS em app.py.

```mermaid
stateDiagram-v2
    [*] --> emitida : emitir
    emitida --> recebimento_provisorio : entregar
    recebimento_provisorio --> avaliacao_qualidade : receber_provisorio
    avaliacao_qualidade --> demanda_correcao : nao_conforme
    avaliacao_qualidade --> avaliacao_aderencia : conforme
    avaliacao_aderencia --> demanda_correcao : nao_aderente
    avaliacao_aderencia --> recebimento_definitivo : aderente
    demanda_correcao --> recebimento_provisorio : corrigido
```

```mermaid
sequenceDiagram
    actor C as Contratada
    participant F as Flask
    participant Q as Consulta de entregas
    participant B as SQLite
    C->>F: Abrir fila de vencidas
    F->>Q: Consultar com data de Brasília
    Q->>B: Selecionar emitidas vencidas
    B-->>F: Ordens e contratos via consulta
    F-->>C: Lista com links
    C->>F: Abrir detalhe e registrar entrega
    F->>B: Gravar estado, evento e auditoria
    B-->>F: Commit
    F-->>C: Redirecionar ao detalhe
```
