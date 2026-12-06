from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

env_file = Path(__file__).resolve().parents[2] / ".env"


class Settings(BaseSettings):
    app_name: str = "analytic-service"

    mongodb_url: str
    mongo_database: str
    mongo_collection: str

    kafka_bootstrap_server: str
    kafka_payment_topic: str = "payment.events"

    model_config = SettingsConfigDict(
        env_file=env_file,
        env_file_encoding="utf-8",
    )


settings = Settings()
