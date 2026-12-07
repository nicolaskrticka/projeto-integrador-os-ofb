from datetime import timedelta

from sqlalchemy import case, select
from sqlalchemy.orm import joinedload

from models import ServiceOrder


FAIXAS = {
    'vencida': 'Vencidas',
    'proxima': 'Vencem em até 7 dias',
    'futura': 'Após 7 dias',
    'sem_prazo': 'Sem prazo',
}


def consultar_entregas(sessao, hoje, faixa='todas'):
    prazo = ServiceOrder.due_date
    grupo = case(
        (prazo.is_(None), 'sem_prazo'),
        (prazo < hoje, 'vencida'),
        (prazo <= hoje + timedelta(days=7), 'proxima'),
        else_='futura',
    )
    consulta = (
        select(ServiceOrder, grupo.label('faixa'))
        .options(joinedload(ServiceOrder.contract))
        .where(ServiceOrder.status == 'emitida')
        .order_by(prazo.is_(None), prazo, ServiceOrder.number)
    )
    if faixa != 'todas':
        consulta = consulta.where(grupo == faixa)
    return sessao.execute(consulta).all()
