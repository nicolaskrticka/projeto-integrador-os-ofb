from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

import pytest

from app import app
from entregas import consultar_entregas
from models import AuditLog, Contract, ServiceOrder, User, WorkflowEvent, db


@pytest.fixture
def cenario(monkeypatch):
    monkeypatch.setitem(app.config, "WTF_CSRF_ENABLED", False)
    with app.app_context():
        usuario = User.query.filter_by(username="gestor").one()
        contrato = Contract.query.first()
        hoje = datetime.now(ZoneInfo("America/Sao_Paulo")).date()
        for numero, dias, estado in [
            ("V1", -1, "emitida"),
            ("H1", 0, "emitida"),
            ("S2", 7, "emitida"),
            ("S1", 7, "emitida"),
            ("F1", 8, "emitida"),
            ("N1", None, "emitida"),
            ("C1", -3, "demanda_correcao"),
            ("P1", -3, "paga"),
        ]:
            db.session.add(
                ServiceOrder(
                    number=numero,
                    contract_id=contrato.id,
                    description="Caso de teste",
                    created_by=usuario.id,
                    status=estado,
                    due_date=hoje + timedelta(days=dias) if dias is not None else None,
                )
            )
        db.session.commit()
    yield hoje
    with app.app_context():
        for tabela in (WorkflowEvent, AuditLog, ServiceOrder):
            db.session.execute(db.delete(tabela))
        db.session.commit()


def entrar(cliente, usuario="gestor", senha="Gestor@123"):
    resposta = cliente.post("/login", data={"username": usuario, "password": senha})
    assert resposta.status_code == 302


@pytest.mark.parametrize(
    ("faixa", "esperadas"),
    [
        ("todas", ["V1", "H1", "S1", "S2", "F1", "N1"]),
        ("vencida", ["V1"]),
        ("proxima", ["H1", "S1", "S2"]),
        ("futura", ["F1"]),
        ("sem_prazo", ["N1"]),
    ],
)
def test_faixas_e_ordem(cenario, faixa, esperadas):
    with app.app_context():
        linhas = consultar_entregas(db.session, cenario, faixa)
        assert [o.number for o, grupo in linhas] == esperadas


def test_navegacao_e_legado(cenario):
    with app.test_client() as c:
        assert c.get("/entregas").status_code == 302
        entrar(c)
        assert "/entregas" in c.get("/").text
        assert c.get("/entregas?faixa=outra").status_code == 400
        completa = c.get("/entregas").text
        for texto in (
            "1 dia de atraso",
            "Vence hoje",
            "Faltam 7 dias",
            "Faltam 8 dias",
            "Data pendente",
        ):
            assert texto in completa
        pagina = c.get("/entregas?faixa=sem_prazo").text
        assert "OS N1" in pagina and "OS H1" not in pagina
        ordem = ServiceOrder.query.filter_by(number="N1").one()
        assert f"/orders/{ordem.id}" in pagina
        assert "Sem prazo" in c.get(f"/orders/{ordem.id}").text
        assert "Sem prazo" in c.get("/orders").text


def test_entrega_com_auditoria(cenario):
    with app.test_client() as c:
        entrar(c, "contratada", "Empresa@123")
        c.get("/entregas")
        ordem = ServiceOrder.query.filter_by(number="V1").one()
        oid = ordem.id
        rota = f"/orders/{oid}/transition"
        c.post(
            rota,
            data={"action": "entregar", "notes": "Recebido conforme protocolo 82."},
        )
        assert "Nenhuma entrega nesta seleção" in c.get("/entregas?faixa=vencida").text
        assert (
            WorkflowEvent.query.filter_by(order_id=oid, action="entregar").count() == 1
        )
        assert AuditLog.query.filter_by(entity_id=oid, action="TRANSITION").count() == 1
        assert db.session.get(ServiceOrder, oid).status == "recebimento_provisorio"


def test_gestor_consulta_sem_entregar(cenario):
    with app.test_client() as c:
        entrar(c)
        c.get("/entregas")
        oid = ServiceOrder.query.filter_by(number="V1").one().id
        c.post(
            f"/orders/{oid}/transition",
            data={"action": "entregar", "notes": "Registro indevido"},
        )
        assert "OS V1" in c.get("/entregas?faixa=vencida").text
        assert WorkflowEvent.query.filter_by(order_id=oid).count() == 0
