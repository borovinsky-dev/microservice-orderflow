from pymongo import AsyncMongoClient

from app.config import settings

mongodb_client = AsyncMongoClient[Any](settings.mongodb_url)

events_collection = mongodb_client[settings.mongo_database][settings.mongo_collection]
