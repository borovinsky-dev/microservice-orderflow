from datetime import datetime

from pydantic import BaseModel, ConfigDict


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
