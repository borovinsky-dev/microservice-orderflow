from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.user import User


class UserRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    # Получить пользователя по ID
    async def get_by_id(self, user_id: UUID) -> User | None:
        return await self.session.get(User, user_id)

    # Получить пользователя по Email
    async def get_by_email(self, email: str) -> User | None:
        query = select(User).where(User.email == email)
        result = await self.session.execute(query)
        return result.scalar_one_or_none()

    # Создать пользователя
    async def create(self, user: User) -> User:
        self.session.add(user)
        await self.session.flush()
        return user

    # Обновить пользователя
    async def update(self, user: User, data_update: dict) -> User:
        for key, value in data_update.items():
            setattr(user, key, value)

        await self.session.flush()
        return user

    # Удалить пользователя
    async def delete(self, user: User) -> None:
        await self.session.delete(user)
        await self.session.flush()
