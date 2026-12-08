from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

env_file = Path(__file__).resolve().parents[2] / ".env"


class Settings(BaseSettings):
    app_name: str = "payment-service"
    db_url: str
    db_user: str
    db_pass: str

    rabbitmq_url: str
    payment_success_routing_key: str
    payment_exchange_name: str

    kafka_bootstrap_servers: str
    kafka_analytic_payment_topic: str

    model_config = SettingsConfigDict(
        env_file=env_file,
        env_file_encoding="utf-8",
    )


settings = Settings()
