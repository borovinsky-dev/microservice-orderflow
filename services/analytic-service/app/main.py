import asyncio
import logging

from pymongo import AsyncMongoClient

from app.config import settings
from app.consumer import consume_events

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


async def main():
    mongodb_client = AsyncMongoClient(settings.mongodb_url)

    try:
        # Проверяем подключение к MongoDB
        await mongodb_client.admin.command("ping")
        logger.info("MongoDB connection established")

        # Получаем коллекцию для аналитических событий
        collection = mongodb_client[settings.mongodb_database][
            settings.mongodb_collection
        ]

        # Запускаем Kafka Consumer
        logger.info("Starting Kafka consumer")
        await consume_events(collection)

    except Exception:
        logger.exception("Analytics service failed")
        raise

    finally:
        await mongodb_client.close()
        logger.info("MongoDB connection closed")


if __name__ == "__main__":
    asyncio.run(main())
