"""Gera um banco exclusivo de demonstração com datas relativas a Brasília."""

import os
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

arquivo = Path(__file__).resolve().with_name("demonstracao.db")
os.environ["DATABASE_URL"] = "sqlite:///" + arquivo.as_posix()

from app import app
from models import Contract, ServiceOrder, User, WorkflowEvent, db


def preparar():
    hoje = datetime.now(ZoneInfo("America/Sao_Paulo")).date()
    gestor = User.query.filter_by(username="gestor").one()
    contrato = Contract.query.order_by(Contract.id).first()
    for numero, tipo, objeto, dias in [
        ("DEMO-01", "OS", "Revisar os projetores do laboratório", -1),
        ("DEMO-02", "OFB", "Entregar os cabos de rede", 7),
        ("DEMO-03", "OS", "Instalar os monitores da sala", 8),
    ]:
        if ServiceOrder.query.filter_by(number=numero).first():
            continue
        ordem = ServiceOrder(
            number=numero,
            kind=tipo,
            description=objeto,
            due_date=hoje + timedelta(days=dias),
            contract_id=contrato.id,
            created_by=gestor.id,
            value=500,
        )
        db.session.add(ordem)
        db.session.flush()
        db.session.add(
            WorkflowEvent(
                order_id=ordem.id,
                actor_id=gestor.id,
                action="emitir",
                to_status="emitida",
                notes="Cenário sintético da defesa.",
            )
        )
    db.session.commit()


if __name__ == "__main__":
    with app.app_context():
        preparar()
    app.run(host="127.0.0.1", port=5000)
