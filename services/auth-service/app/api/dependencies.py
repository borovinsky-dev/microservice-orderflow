from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.db_connection import get_async_session

from app.services.auth import AuthService


def get_auth_service(
    session: AsyncSession = Depends(get_async_session),
) -> AuthService:
    return AuthService(session)


AsyncServiceDep = Annotated[
    AuthService,
    Depends(get_auth_service),
]
