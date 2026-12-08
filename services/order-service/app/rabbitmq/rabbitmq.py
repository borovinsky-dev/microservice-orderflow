import json
import logging
from typing import Any

import aio_pika
from aio_pika.abc import AbstractRobustConnection

from app.db.db_connection import async_session_factory
from app.models.order import Order

logger = logging.getLogger(__name__)


async def start_payment_consumer(
    rabbitmq_url: str,
    exchange_name: str,
    routing_key: str,
    queue_name: str,
) -> tuple[AbstractRobustConnection, Any, str]:
    connection = await aio_pika.connect_robust(rabbitmq_url)
    channel = await connection.channel()
    await channel.set_qos(prefetch_count=1)

    exchange = await channel.declare_exchange(
        exchange_name,
        type=aio_pika.ExchangeType.DIRECT,
        durable=True,
    )

    queue = await channel.declare_queue(queue_name, durable=True)

    await queue.bind(exchange, routing_key=routing_key)

    async def handle_payment_event(message: aio_pika.IncomingMessage) -> None:
        async with message.process():
            event: dict[str, Any] = json.loads(message.body)
            order_id = event["order_id"]
            payment_status = event["status"]

            async with async_session_factory() as session:
                order = await session.get(Order, order_id)
                if order is None:
                    logger.error("Payment event references missing order %s", order_id)
                    return

                if payment_status == "succeeded":
                    order.status = "paid"
                elif payment_status == "failed":
                    order.status = "payment_failed"
                else:
                    logger.warning(
                        "Ignoring unsupported payment status %s for order %s",
                        payment_status,
                        order_id,
                    )
                    return

                await session.commit()
                logger.info("Order %s status updated to %s", order_id, order.status)

    consumer_tag = await queue.consume(handle_payment_event)
    logger.info("Payment event consumer started on queue %s", queue_name)
    return connection, queue, consumer_tag
