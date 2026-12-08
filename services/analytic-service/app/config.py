from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

from pydantic import Field

env_file = Path(__file__).resolve().parents[2] / ".env"


class Settings(BaseSettings):
    app_name: str = "analytic-service"

    mongodb_url: str = Field(validation_alias="MONGODB_URL")
    mongo_database: str = Field(validation_alias="MONGODB_DATABASE")
    mongo_collection: str = Field(validation_alias="MONGODB_COLLECTION")

    kafka_bootstrap_server: str
    kafka_payment_topic: str = "payment.events"

    model_config = SettingsConfigDict(
        env_file=env_file,
        env_file_encoding="utf-8",
    )


settings = Settings()
