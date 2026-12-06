from aio_pika.abc import AbstractExchange
from aiokafka import AIOKafkaProducer
import asyncio
from app.repositories.payment import PaymentRepository
from app.models.payment import Payment
from app.schemas.payment import PaymentCreateSchema, PaymentResponseSchema
from app.rabbitmq.rabbitmq import publish_json
from app.core.config import settings
from app.kafka.kafka import publish_kafka_event
from app.events.events import build_payment_succeeded_event


class PaymentService:
    def __init__(self, repo: PaymentRepository):
        self.repo = repo

    async def create(self, payment_data: PaymentCreateSchema) -> PaymentResponseSchema:
        payment = Payment(**payment_data.model_dump(exclude={"user_id"}))
        created_payment = await self.repo.create(payment)
        await self.repo.session.commit()
        return PaymentResponseSchema.model_validate(created_payment)

    async def get(self, payment_id: str) -> PaymentResponseSchema | None:
        payment = await self.repo.get_by_id(payment_id)
        if payment is None:
            return None
        return PaymentResponseSchema.model_validate(payment)

    async def payment_complete(
        self,
        payment: PaymentResponseSchema,
        order_id: str,
        amount: int,
        exchange: AbstractExchange,
        kafka_producer: AIOKafkaProducer,
    ) -> PaymentResponseSchema:
        payment_orm = await self.repo.get_by_id(payment.id)

        if payment_orm is None:
            raise LookupError(f"Payment {payment.id} was not found")

        await asyncio.sleep(4)

        payment_orm.status = "succeeded"

        await self.repo.session.commit()
        await self.repo.session.refresh(payment_orm)

        event = build_payment_succeeded_event(
            payment_id=str(payment_orm.id),
            order_id=order_id,
            amount=amount,
        )

        await publish_json(
            exchange,
            settings.payment_success_routing_key,
            payload=event,
        )

        await publish_kafka_event(
            producer=kafka_producer,
            topic=settings.kafka_analytic_payment_topic,
            event=event,
        )

        return PaymentResponseSchema.model_validate(payment_orm)
