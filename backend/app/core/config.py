"""Runtime settings loaded from the environment and the project .env file."""

from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

BACKEND_DIR = Path(__file__).resolve().parents[2]
PROJECT_DIR = BACKEND_DIR.parent


class Settings(BaseSettings):
    database_url: str = "mysql+pymysql://ewd:ewd_pass_123@127.0.0.1:3308/early_warning_db"
    secret_key: str = "dev-only-early-warning-dashboard-change-me"
    token_hours: int = 12
    jitsi_domain: str = "meet.jit.si"
    cors_origins: str = "http://localhost:5173,http://127.0.0.1:5173"

    model_config = SettingsConfigDict(
        env_file=(PROJECT_DIR / ".env", BACKEND_DIR / ".env"),
        extra="ignore",
    )

    @property
    def normalized_database_url(self) -> str:
        """Normalize Railway MySQL and Supabase PostgreSQL URLs for SQLAlchemy."""
        url = self.database_url.strip()
        if url.startswith("mysql://"):
            return "mysql+pymysql://" + url[len("mysql://"):]
        if url.startswith("postgres://"):
            return "postgresql+psycopg2://" + url[len("postgres://"):]
        if url.startswith("postgresql://"):
            return "postgresql+psycopg2://" + url[len("postgresql://"):]
        return url

    @property
    def cors_origin_list(self) -> list[str]:
        return [o.strip().rstrip("/") for o in self.cors_origins.split(",") if o.strip()]


@lru_cache
def get_settings() -> Settings:
    return Settings()
