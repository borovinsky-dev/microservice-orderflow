from datetime import datetime
from pydantic import BaseModel, ConfigDict, EmailStr


# Регистрация
class UserBase(BaseModel):
    email: EmailStr
    password: str


class UserLogin(UserBase):
    pass


class UserRegister(UserBase):
    pass


# Данные пользователя в ответе
class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    email: EmailStr


class UserTokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    expires_in: int
    user: UserResponse
