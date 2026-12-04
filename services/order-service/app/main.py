from contextlib import asynccontextmanager
import logging
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.models.base import Base
from app.db.db_connection import engine
from app.api.order import router as order_router
from app.core.config import settings
from app.rabbitmq.rabbitmq import start_payment_consumer

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Database engine starting")
    async with engine.begin() as connection:
        await connection.run_sync(Base.metadata.create_all)

    logger.info("Starting RabbitMQ consumer")
    rabbit_connection, payment_queue, consumer_tag = await start_payment_consumer(
        rabbitmq_url=settings.rabbitmq_url,
        exchange_name=settings.payment_exchange_name,
        routing_key=settings.payment_success_routing_key,
        queue_name=settings.payment_queue_name,
    )
    logger.info("RabbitMQ consumer successfully started")
    try:
        yield
    finally:
        await payment_queue.cancel(consumer_tag)
        await rabbit_connection.close()
        logger.info("Database engine ending")
        await engine.dispose()


def create_app() -> FastAPI:
    app = FastAPI(lifespan=lifespan)

    # app.add_middleware(
    #     CORSMiddleware,
    #     allow_origins=["http://localhost:5173"],
    #     allow_credentials=True,
    #     allow_methods=["*"],
    #     allow_headers=["*"],
    # )

    app.include_router(order_router)

    return app


app = create_app()
