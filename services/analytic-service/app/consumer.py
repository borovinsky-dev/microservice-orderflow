from pymongo.asynchronous.collection import AsyncCollection
from aiokafka import AIOKafkaConsumer, ConsumerRecord
from app.config import settings


async def save_event(
    collection: AsyncCollection,
    message: ConsumerRecord,
):
    event = json.loads(message.value)
    await collection.insert_one(event)


async def consume_events(collection: AsyncCollection):
    consumer = AIOKafkaConsumer(
        settings.kafka_payment_topic,
        bootstrap_servers=settings.kafka_bootstrap_server,
        group_id="analytics-service",
    )

    await consumer.start()

    try:
        async for message in consumer:
            await save_event(collection, message)
    finally:
        await consumer.stop()
