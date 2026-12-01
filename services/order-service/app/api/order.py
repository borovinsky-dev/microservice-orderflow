from fastapi import APIRouter, status

from app.api.dependencies import OrderServiceDep

from app.schemas.order import OrderCreate, OrderResponse

router = APIRouter(prefix="/orders", tags=["order"])


@router.post(
    "/create", response_model=OrderResponse, status_code=status.HTTP_201_CREATED
)
async def create(
    order_create: OrderCreate, order_service_dep: OrderServiceDep
) -> OrderResponse:
    return await order_service_dep.create(order_create)


@router.get(
    "/get/{order_id}", response_model=OrderResponse, status_code=status.HTTP_200_OK
)
async def get(order_id: str, order_service_dep: OrderServiceDep):
    return await order_service_dep.get(order_id)
