from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.db_connection import get_async_session
from app.repositories.order import OrderRepository
from app.services.order import OrderService
from app.clients.catalog_client import CatalogClient
from app.clients.payment_client import PaymentClient
from app.core.config import settings


def get_catalog_client() -> CatalogClient:
    return CatalogClient(base_url=settings.catalog_service_url)


def get_payment_client() -> PaymentClient:
    return PaymentClient(base_url=settings.payment_service_url)


def get_order_repository(
    session: Annotated[AsyncSession, Depends(get_async_session)],
) -> OrderRepository:
    return OrderRepository(session)


def get_order_service(
    repo: Annotated[OrderRepository, Depends(get_order_repository)],
    catalog_client: Annotated[CatalogClient, Depends(get_catalog_client)],
    payment_client: Annotated[PaymentClient, Depends(get_payment_client)],
) -> OrderService:
    return OrderService(repo, catalog_client, payment_client)


OrderServiceDep = Annotated[
    OrderService,
    Depends(get_order_service),
]
