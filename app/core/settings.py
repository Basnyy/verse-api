from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="APP_", env_file=".env", extra="ignore")

    upstream_base_url: str = "https://bible-api.deno.dev"
    default_version: str = "rv1960"

    topics_path: Path = Path("topics.json")
    favorites_path: Path = Path("data/favorites.json")


settings = Settings()
