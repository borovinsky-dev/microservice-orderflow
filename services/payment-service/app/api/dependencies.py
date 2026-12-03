from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.db_connection import get_async_session
from app.repositories.payment import PaymentRepository
from app.services.payment import PaymentService


def get_payment_repository(
    session: Annotated[AsyncSession, Depends(get_async_session)],
) -> PaymentRepository:
    return PaymentRepository(session)


def get_product_service(
    repo: Annotated[PaymentRepository, Depends(get_payment_repository)],
) -> PaymentService:
    return PaymentService(repo)


PaymentServiceDep = Annotated[
    PaymentService,
    Depends(get_product_service),
]
