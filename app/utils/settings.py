"""Application settings and cached access to environment-backed configuration."""

from functools import lru_cache
from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Runtime configuration loaded from environment variables or .env files."""
    app_name: str = "Automated Data Processing & Validation Platform"
    environment: str = "development"
    source_api_url: str = "mock://sample"
    storage_mode: str = "local"
    local_output_path: Path = Field(default=Path("data/output/records.json"))
    mongo_uri: str | None = None
    mongo_db: str = "data_platform"
    validation_max_error_count: int = 50

    model_config = SettingsConfigDict(
        env_file=".env",
        env_prefix="DATA_PLATFORM_",
        extra="ignore",
    )


@lru_cache
def get_settings() -> Settings:
    """Return a cached ``Settings`` instance so repeated lookups are cheap."""
    return Settings()
