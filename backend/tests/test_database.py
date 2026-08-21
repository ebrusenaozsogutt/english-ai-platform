import pytest
from app.core.config import Settings
from app.db.base import Base
from app.db.health import check_database_health


def test_database_url_is_created_from_settings() -> None:
    settings = Settings(
        postgres_host="db.example.test",
        postgres_port=5544,
        postgres_db="english_test",
        postgres_user="english_user",
        postgres_password="safe password",
    )

    assert settings.database_url == (
        "postgresql+psycopg://english_user:safe%20password@"
        "db.example.test:5544/english_test"
    )


def test_sqlalchemy_base_is_available() -> None:
    assert Base.metadata is not None


@pytest.mark.integration
def test_postgresql_connection() -> None:
    if not check_database_health():
        pytest.skip("PostgreSQL development database is unavailable")
