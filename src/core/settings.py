import sys
from functools import cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    KAFKA_URL: str | None = None


    class Config:
        env_file = ".env"


class TestSettings(BaseSettings):
    model_config = SettingsConfigDict(env_file="test.env")


@cache
def get_settings() -> Settings | TestSettings:
    if "pytest" in sys.modules:
        return TestSettings()
    return Settings()
