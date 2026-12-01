from datetime import datetime

from pydantic import BaseModel, ConfigDict

from app.schemas.item import ItemResponse, ItemCreate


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

    user_id: str
    items: list[ItemCreate]
