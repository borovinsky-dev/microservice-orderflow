from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.db_connection import get_async_session
from app.repositories.product import ProductRepository
from app.services.product import ProductService


def get_product_repository(
    session: Annotated[AsyncSession, Depends(get_async_session)],
) -> ProductRepository:
    return ProductRepository(session)


def get_product_service(
    repo: Annotated[ProductRepository, Depends(get_product_repository)],
) -> ProductService:
    return ProductService(repo)


ProductServiceDep = Annotated[
    ProductService,
    Depends(get_product_service),
]
