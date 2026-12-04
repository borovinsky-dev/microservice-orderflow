from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import SecretStr

env_file = Path(__file__).resolve().parents[2] / ".env"


class Settings(BaseSettings):
    app_name: str = "auth-service"
    db_url: str
    db_user: str
    db_pass: str

    jwt_secret: SecretStr
    jwt_algorithm: str
    access_token_expire_minutes: int

    model_config = SettingsConfigDict(
        env_file=env_file,
        env_file_encoding="utf-8",
    )


settings = Settings()
