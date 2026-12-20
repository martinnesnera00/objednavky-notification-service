from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict

class DatabaseSettings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="DATABASE_",env_file=".env",extra="ignore")

    url: str

class KafkaSettings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="KAFKA_",env_file=".env",extra="ignore")

    bootstrap_servers: str
    group_id: str


@lru_cache
def get_database_settings() -> DatabaseSettings:
    return DatabaseSettings()

@lru_cache
def get_kafka_settings() -> KafkaSettings:
    return KafkaSettings()