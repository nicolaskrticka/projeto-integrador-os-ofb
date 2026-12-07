from datetime import timedelta

from sqlalchemy import case, select
from sqlalchemy.orm import joinedload

from models import ServiceOrder

FAIXAS = {
    "vencida": "Vencidas",
    "proxima": "Vencem em até 7 dias",
    "futura": "Após 7 dias",
    "sem_prazo": "Sem prazo",
}


def consultar_entregas(sessao, hoje, faixa="todas"):
    prazo = ServiceOrder.due_date
    grupo = case(
        (prazo.is_(None), "sem_prazo"),
        (prazo < hoje, "vencida"),
        (prazo <= hoje + timedelta(days=7), "proxima"),
        else_="futura",
    )
    consulta = (
        select(ServiceOrder, grupo.label("faixa"))
        .options(joinedload(ServiceOrder.contract))
        .where(ServiceOrder.status == "emitida")
        .order_by(prazo.is_(None), prazo, ServiceOrder.number)
    )
    if faixa != "todas":
        consulta = consulta.where(grupo == faixa)
    return sessao.execute(consulta).all()


def tempo_ate_entrega(prazo, hoje):
    if prazo is None:
        return "Data pendente"
    dias = (prazo - hoje).days
    if dias == 0:
        return "Vence hoje"
    unidade = "dia" if abs(dias) == 1 else "dias"
    if dias < 0:
        return f"{abs(dias)} {unidade} de atraso"
    return f"Faltam {dias} dias" if dias > 1 else "Falta 1 dia"
