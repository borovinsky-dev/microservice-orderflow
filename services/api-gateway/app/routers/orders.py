from fastapi import APIRouter, status, Depends

from app.api_client import request_service
from app.config import settings
from app.schemas import OrderCreate, OrderResponse
from app.auth import CurrentUser, get_current_user

router = APIRouter(prefix="/orders", tags=["order"])


@router.post("/create", response_model=OrderResponse)
async def create_order(
    payload: OrderCreate,
    current_user: CurrentUser = Depends(get_current_user),
) -> OrderResponse:
    return await request_service(
        method="POST",
        url=f"{settings.order_service_url}/orders/create",
        json_body=payload.model_dump(mode="json"),
        headers={"X-User-ID": current_user.id},
    )


@router.get("/get/{order_id}", response_model=OrderResponse)
async def get_order(
    order_id: str,
    current_user: CurrentUser = Depends(get_current_user),
) -> OrderResponse:
    return await request_service(
        method="GET",
        url=f"{settings.order_service_url}/orders/get/{order_id}",
        headers={"X-User-ID": current_user.id},
    )
