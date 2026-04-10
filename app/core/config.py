"""Application settings."""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    app_name: str = "Migrated FastAPI Backend"
    database_url: str = "sqlite+aiosqlite:///./app.db"
    secret_key: str = "change-me-to-a-secure-random-string"


settings = Settings()
