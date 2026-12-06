from contextlib import asynccontextmanager
import logging
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from aiokafka import AIOKafkaProducer
from app.models.base import Base
from app.db.db_connection import engine
from app.core.config import settings
from app.api.payment import router as payment_router
from app.rabbitmq.rabbitmq import connect_rabbitmq, declare_payment_exchange
from app.kafka.kafka import create_kafka_producer

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    rabbitmq_connection = None
    kafka_producer: AIOKafkaProducer | None = None

    try:
        logger.info("Database engine starting")

        async with engine.begin() as connection:
            await connection.run_sync(Base.metadata.create_all)

        logger.info("Connecting to RabbitMQ")

        rabbitmq_connection = await connect_rabbitmq(settings.rabbitmq_url)

        rabbitmq_channel = await rabbitmq_connection.channel()

        payment_exchange = await declare_payment_exchange(
            rabbitmq_channel,
            settings.payment_exchange_name,
        )

        logger.info("Connecting Kafka Producer")

        kafka_producer = await create_kafka_producer()
        await kafka_producer.start()

        app.state.rabbitmq_connection = rabbitmq_connection
        app.state.rabbitmq_channel = rabbitmq_channel
        app.state.payment_exchange = payment_exchange
        app.state.kafka_producer = kafka_producer

        logger.info("RabbitMQ connection ready")
        logger.info("Kafka Producer ready")

        yield

    finally:
        logger.info("Shutting down payment service resources")

        try:
            if kafka_producer is not None:
                await kafka_producer.stop()
        finally:
            try:
                if rabbitmq_connection is not None:
                    await rabbitmq_connection.close()
            finally:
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

    app.include_router(payment_router)

    return app


app = create_app()
