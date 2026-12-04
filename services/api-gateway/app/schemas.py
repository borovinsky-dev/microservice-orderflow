from datetime import datetime
from pydantic import BaseModel, ConfigDict, EmailStr


# Auth-схемы
class UserBase(BaseModel):
    email: EmailStr
    password: str


class UserLogin(UserBase):
    pass


class UserRegister(UserBase):
    pass


class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    email: EmailStr


class UserTokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    expires_in: int
    user: UserResponse


# Order-схемы


class ItemCreate(BaseModel):
    "Добавление продукта и его количества в заказ"

    product_id: str
    quantity: int


class ItemResponse(BaseModel):
    """Возвращает из БД выбранный пользователем товар"""

    model_config = ConfigDict(from_attributes=True)
    order_id: str
    product_id: str
    product_name: str
    quantity: int
    unit_price: int


class ItemFromCatalog(BaseModel):
    "Возвращает с эндпоинта catalog-service"

    id: str
    name: str
    price: int


class OrderResponse(BaseModel):
    """Информация о заказе"""

    model_config = ConfigDict(from_attributes=True)

    id: str
    user_id: str
    status: str
    total_amount: int
    created_at: datetime
    items: list[ItemResponse]


class OrderCreate(BaseModel):
    """Создание заказа и добавление в него продуктов"""

    items: list[ItemCreate]


# Product-схемы


class ProductCreate(BaseModel):

    name: str
    description: str
    price: int
    image: str
    category: str


class ProductUpdate(BaseModel):

    name: str | None = None
    description: str | None = None
    price: int | None = None
    image: str | None = None
    category: str | None = None


class ProductResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: str
    name: str
    description: str
    price: int
    image: str
    category: str
