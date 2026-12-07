# OS/OFB Lab

Aplicação didática completa para demonstrar arquitetura em camadas, autenticação, autorização por papéis, CRUD, persistência SQLite, workflow OS/OFB, trilha de auditoria, pesquisa e relatórios.

## Execução no Windows PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

Acesse `http://127.0.0.1:5000`.

## Execução no Linux/WSL2

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

## Ver o banco com o DB Browser for SQLite

Baixe em https://sqlitebrowser.org/dl/ , abra `os_ofb.db`, aba *Browse Data*, tabela `user`.

## Roteiro da demonstração

1. Entre como `gestor`, cadastre um contrato e emita uma OS.
2. Entre como `contratada`, registre a entrega.
3. Entre como `fiscaltec`, faça o recebimento provisório e avalie a qualidade.
4. Use `fiscaladm` para aderência, regularidades e liquidação.
5. Simule não conformidade e o ciclo de correção.
6. Abra Relatórios e exporte CSV.
7. Entre como `admin` para inspecionar a trilha de auditoria.

## Segurança demonstrada

- Senhas com hash Werkzeug, sessões HttpOnly/SameSite, CSRF em formulários, autorização RBAC no servidor, limite simples de tentativas de login, validação de entrada, ORM contra injeção SQL e cabeçalhos CSP/X-Frame-Options.
- Em produção: defina `SECRET_KEY`, TLS, `COOKIE_SECURE=1`, banco gerenciado, logs centralizados, cofre de segredos, backup e monitoramento.

Assinatura acadêmica: CEUB · Professor Uender Amaral

# Projeto Integrador · Opção A · v1.1.0

O incremento acrescenta **Fila de entregas** ao menu. O foco é escolher a primeira entrega a acompanhar por prazo. O aplicativo completo e o fluxo até pagamento continuam disponíveis. Use Python 3.12. O arquivo SQLite citado na árvore original não veio nos anexos. A primeira inicialização cria usuários e contrato fictícios. Nenhuma base real acompanha o pacote.

## Demonstração em quatro minutos

1. Após instalar as dependências pelos comandos acima, execute `python demo.py` no lugar de `python app.py`. Abra http://127.0.0.1:5000.
2. Entre como `contratada` com a senha acadêmica `Empresa@123`. Abra **Fila de entregas**. A primeira execução prepara uma OS vencida ontem, uma OFB em D+7 e uma OS em D+8.
3. Filtre **Vencidas**, abra **DEMO-01**, selecione **Objeto entregue**, informe “Entrega conferida no laboratório” e registre a etapa.
4. Observe o evento e retorne à fila. DEMO-01 saiu. Como `admin` (senha `Admin@123`), consulte a auditoria. Como `gestor` (senha `Gestor@123`), consulte a fila e o detalhe.
5. O cenário usa somente demonstracao.db. Para repetir do zero, pare o servidor e renomeie esse arquivo antes de reiniciar. A execução normal usa os_ofb.db. As contas e os dados são didáticos.

## Reproduzir a verificação

```shell
python -m coverage run -m pytest -q
python -m coverage report -m
```

A suíte utiliza SQLite em memória. O workflow de Actions executa os mesmos comandos. A medição inclui app, config, entregas, forms e models. O relatório local e a verificação pelo protocolo HTTP estão em docs/evidencias/.

## Documentação e gestão

| Para encontrar | Abra |
|---|---|
| Relatório de defesa, fichas, burndown e percurso U1–U7 | docs/Caderno_do_projeto.pdf ou docs/fichas.md |
| Histórias, critérios e prioridades | docs/requisitos.md |
| BPMN importável com coordenadas de exibição | docs/modelos/entrega.bpmn |
| Arquitetura, dados, estados e sequência | docs/modelos/arquitetura.svg, dados.svg e uml.md |
| Protótipo interativo independente | docs/modelos/prototipo.html no navegador |
| Kit oficial de gestão, caminho crítico, EVM e Kanban | docs/Plano_A01_A12.xlsx |
| Decisões e defeitos | docs/decisoes.md |
| Apresentação projetável | docs/Defesa.pdf |

## Recuperar o histórico e publicar

O ZIP contém uma cópia de trabalho pronta e, ao lado dela, historico.bundle. Para obter o repositório versionado em outro diretório, execute na pasta que contém o bundle:

```shell
git clone -b main historico.bundle OS_OFB_git
cd OS_OFB_git
git log --oneline --graph --all
git show v1.1.0 --stat
```

No GitHub, a equipe precisa de um repositório vazio e permissão de escrita. O remoto origin de um clone de bundle inicialmente aponta para o arquivo local. Preserve o histórico com:

```shell
git remote rename origin pacote
git remote add origin URL_DO_REPOSITORIO
git push -u origin main
git push origin refs/remotes/pacote/feature/fila-entregas:refs/heads/feature/fila-entregas
git push origin v1.1.0
```

A integração do incremento já existe no histórico local. Para abrir um PR real de revisão da evolução, envie a referência base-aula como branch de comparação e abra o PR da branch feature/fila-entregas para essa base: `git push origin base-aula:refs/heads/revisao-base`. Confira o diff antes de solicitar revisão. Em Actions, verifique a execução; em Releases, publique a tag v1.1.0 com as notas abaixo. Registre URLs e número do PR no caderno após a publicação.

**Notas da versão.** Nova consulta autenticada por urgência, navegação para registro de entrega, tratamento de datas ausentes, demonstração isolada e testes. Não há migração de tabelas. O acesso global segue o protótipo didático original. Desempenho em escala, homologação com usuários e aceite docente permanecem pendentes.
