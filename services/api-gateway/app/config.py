from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import SecretStr

env_file = Path(__file__).resolve().parents[1] / ".env"


class Settings(BaseSettings):
    app_name: str = "api-service"

    jwt_secret: SecretStr
    jwt_algorithm: str

    catalog_service_url: str
    order_service_url: str
    auth_service_url: str

    model_config = SettingsConfigDict(
        env_file=env_file,
        env_file_encoding="utf-8",
    )


settings = Settings()
