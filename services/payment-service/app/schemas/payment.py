from datetime import datetime

from pydantic import BaseModel, ConfigDict


class PaymentCreateSchema(BaseModel):

    order_id: str
    # user_id: str
    status: str
    amount: int


class PaymentResponseSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    order_id: str
    status: str
    amount: int
    created_at: datetime
