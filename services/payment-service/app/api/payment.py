from fastapi import APIRouter, status, Request

from app.schemas.payment import PaymentCreateSchema, PaymentResponseSchema

from app.api.dependencies import PaymentServiceDep

router = APIRouter(prefix="/payments", tags=["payment"])


@router.get(
    "/get/{payment_id}",
    response_model=PaymentResponseSchema,
    status_code=status.HTTP_200_OK,
)
async def get(payment_id: str, payment_service_dep: PaymentServiceDep):
    return await payment_service_dep.get(payment_id)


@router.post(
    "/create",
    response_model=PaymentResponseSchema,
    status_code=status.HTTP_201_CREATED,
)
async def create(
    request: Request,
    payment_create: PaymentCreateSchema,
    payment_service_dep: PaymentServiceDep,
):
    payment = await payment_service_dep.create(payment_create)

    return await payment_service_dep.payment_complete(
        payment,
        order_id=payment_create.order_id,
        amount=payment_create.amount,
        exchange=request.app.state.payment_exchange,
        kafka_producer=request.app.state.kafka_producer,
    )
