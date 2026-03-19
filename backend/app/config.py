from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    DATABASE_URL: str = (
        "postgresql+asyncpg://postgres:postgres@race-warehouse-db:5432/race_warehouse"
    )
    APP_TITLE: str = "Race Warehouse API"
    APP_DESCRIPTION: str = "API для учёта товаров на складах поставщика картинг-оборудования"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = True

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()
