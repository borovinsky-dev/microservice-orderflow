from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

env_file = Path(__file__).resolve().parents[1] / ".env"


class Settings(BaseSettings):
    app_name: str = "order-service"
    db_url: str
    db_user: str
    db_pass: str

    catalog_service_url: str

    model_config = SettingsConfigDict(
        env_file=env_file,
        env_file_encoding="utf-8",
    )


settings = Settings()


if __name__ == "__main__":
    print(settings.db_url)
