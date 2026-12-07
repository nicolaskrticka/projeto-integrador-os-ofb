OS/OFB — PROJETO INTEGRADOR | OPÇÃO A

A fila organiza as primeiras entregas por prazo. O detalhe da ordem continua registrando entrega, fiscalização, correções e pagamento. Consulte PRA_TU.txt para localizar cada item da avaliação.

ABRIR NO WINDOWS
Na pasta que contém app.py, abra o PowerShell. Use Python 3.12.
  py -3.12 -m venv .venv
  .\.venv\Scripts\python.exe -m pip install -r requirements.txt
  .\.venv\Scripts\python.exe -m pytest -q
  .\.venv\Scripts\python.exe demo.py

Abra http://127.0.0.1:5000. Conta de demonstração: contratada / Empresa@123.
No menu Fila de entregas, filtre Vencidas e abra DEMO-01. Selecione Objeto entregue, descreva a entrega e registre. Confira o evento, volte à fila e limpe o filtro. Sobram duas ordens.
Gestor: gestor / Gestor@123. Administrador: admin / Admin@123.

DADOS E RECUPERAÇÃO
demo.py prepara demonstracao.db com três ordens fictícias. Para repetir do zero, pare o servidor com Ctrl+C, renomeie esse banco e execute demo.py de novo.
Para o sistema normal, execute app.py no lugar de demo.py. O primeiro acesso ao módulo inicializa a base local os_ofb.db com dados didáticos. DATABASE_URL permite escolher outra base. A demonstração usa sua própria base.
Antes de trocar de versão, pare o servidor e copie o SQLite. Para recuperar, use uma cópia do banco num diretório separado com a versão anterior do código. Confira login, quantidade de ordens e uma ordem conhecida.

TESTES E AMBIENTE
  .\.venv\Scripts\python.exe -m coverage run -m pytest -q
  .\.venv\Scripts\python.exe -m coverage report -m
No Linux, crie o ambiente com python3 -m venv .venv e substitua .\.venv\Scripts\python.exe por .venv/bin/python.
As configurações ficam em config.py. Para publicação com HTTPS, definir SECRET_KEY fora do código e COOKIE_SECURE=1. As credenciais fornecidas destinam-se ao laboratório.
Saúde local: abra /login e confira a resposta; faça login e carregue /entregas para verificar a leitura do banco. O servidor mostra as requisições no terminal. A auditoria registra ações da aplicação.

GIT E PUBLICAÇÃO
Na pasta do ZIP que contém historico.bundle:
  git clone -b main historico.bundle OS_OFB_git
  cd OS_OFB_git
  git log --oneline --graph --all
Para um repositório NOVO e VAZIO no GitHub, no clone:
  git remote rename origin pacote
  git remote add origin URL_HTTPS_DO_SEU_REPOSITORIO
  git push origin refs/tags/base-aula:refs/heads/main
  git switch -c entrega/fila-de-entregas
  git push -u origin entrega/fila-de-entregas
  git push origin --tags
Abra o PR da branch entrega/fila-de-entregas para main. Registre os dois defeitos como issues e vincule-os ao PR. Confira os testes em Actions, integre o PR e publique uma release que aponte para a revisão entregue. Guarde os links reais no PRA_TU e na Ficha 10.
