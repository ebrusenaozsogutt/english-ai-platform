from pathlib import Path
from urllib.parse import quote

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

PROJECT_ROOT = Path(__file__).resolve().parents[3]


class Settings(BaseSettings):
    app_env: str = "development"
    api_host: str = "0.0.0.0"
    api_port: int = 8001
    log_level: str = "INFO"
    web_origin: str = "http://localhost:3000"
    web_origins: str = "http://localhost:3000,http://localhost:3001"
    postgres_host: str = "localhost"
    postgres_port: int = 5432
    postgres_db: str = "english_ai_db"
    postgres_user: str = "english_ai"
    postgres_password: SecretStr = Field(default_factory=lambda: SecretStr(""))
    redis_host: str = "localhost"
    redis_port: int = 6379
    redis_db: int = 0
    redis_password: SecretStr = Field(default_factory=lambda: SecretStr(""))

    model_config = SettingsConfigDict(
        env_file=PROJECT_ROOT / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    @property
    def database_url(self) -> str:
        username = quote(self.postgres_user, safe="")
        password = quote(self.postgres_password.get_secret_value(), safe="")
        return (
            f"postgresql+psycopg://{username}:{password}@{self.postgres_host}:"
            f"{self.postgres_port}/{self.postgres_db}"
        )

    @property
    def redis_url(self) -> str:
        password = self.redis_password.get_secret_value()
        if password:
            encoded_password = quote(password, safe="")
            return (
                f"redis://:{encoded_password}@{self.redis_host}:"
                f"{self.redis_port}/{self.redis_db}"
            )

        return f"redis://{self.redis_host}:{self.redis_port}/{self.redis_db}"

    @property
    def allowed_web_origins(self) -> list[str]:
        origins = (origin.strip() for origin in self.web_origins.split(","))
        return [origin for origin in origins if origin]


settings = Settings()
