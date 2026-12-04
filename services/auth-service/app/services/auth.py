from fastapi import HTTPException, status

from sqlalchemy.ext.asyncio import AsyncSession

from app.models.user import User
from app.repositories.user import UserRepository
from app.schemas.user import UserRegister, UserLogin, UserTokenResponse
from app.security.security import password_hash
from app.security.security import create_access_token
from app.core.config import settings


class AuthService:
    def __init__(self, session: AsyncSession):
        self.session = session
        self.repository = UserRepository(session)

    # Регистрация пользователя
    async def register(self, user_data: UserRegister) -> User:
        existed_user = await self.repository.get_by_email(user_data.email)
        if existed_user is not None:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="User already exists",
            )

        email, password = user_data.model_dump().values()
        hash_password = password_hash.hash(password)
        new_user = User(email=email, password_hash=hash_password)
        await self.repository.create(new_user)
        await self.session.commit()
        return new_user

    # Аутентификация пользователя
    async def login(self, user_data: UserLogin) -> UserTokenResponse:
        user = await self.repository.get_by_email(user_data.email)

        if user is None or not password_hash.verify(
            user_data.password,
            user.password_hash,
        ):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password",
            )

        access_token = create_access_token(user.id)

        return UserTokenResponse(
            access_token=access_token,
            expires_in=settings.access_token_expire_minutes * 60,
            user=user,
        )
