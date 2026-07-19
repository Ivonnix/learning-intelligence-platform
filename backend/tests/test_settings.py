from app.config.settings import Settings


def test_settings_load() -> None:
    """Verifies that Pydantic settings are correctly loaded with expected defaults."""
    settings = Settings()
    assert settings.APP_NAME == "Learning Intelligence Platform"
    assert settings.APP_VERSION == "0.1.0"
    assert isinstance(settings.DEBUG, bool)
    assert settings.LOG_LEVEL in ("DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL")
    assert settings.DATABASE_URL.startswith("postgresql")
    assert settings.REDIS_URL.startswith("redis")
