from app.core.config import Settings


def test_log_level_is_read_from_settings() -> None:
    settings = Settings(log_level="DEBUG")

    assert settings.log_level == "DEBUG"


def test_allowed_web_origins_are_split_from_config() -> None:
    settings = Settings(web_origins="http://localhost:3000,http://localhost:3001")

    assert settings.allowed_web_origins == [
        "http://localhost:3000",
        "http://localhost:3001",
    ]
