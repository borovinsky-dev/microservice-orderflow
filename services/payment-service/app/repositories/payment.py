from sqlalchemy.ext.asyncio import AsyncSession
from app.models.payment import Payment


class PaymentRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_by_id(self, payment_id: str) -> Payment | None:
        return await self.session.get(Payment, payment_id)

    async def create(self, payment_orm: Payment) -> Payment:
        self.session.add(payment_orm)
        await self.session.flush()
        return payment_orm
