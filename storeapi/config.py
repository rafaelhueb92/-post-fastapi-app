from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional
from functools import lru_cache


class BaseConfig(BaseSettings):
    ENV_STATE: Optional[str] = None
    model_config = SettingsConfigDict(
        env_file=".env", env_file_encoding="utf-8", case_sensitive=True, extra="ignore"
    )


class GlobalConfig(BaseConfig):
    APP_NAME: str = "Posts API"
    APP_DESCRIPTION: str = "A simple FastAPI app for managing user posts and comments."
    DEBUG: bool = False
    DATABASE_URL: Optional[str] = None
    DB_FORCE_ROLL_BACK: bool = False


class DevConfig(GlobalConfig):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        env_prefix="DEV_",
        case_sensitive=True,
        extra="ignore",
    )


class ProdConfig(GlobalConfig):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        env_prefix="PROD_",
        case_sensitive=True,
        extra="ignore",
    )


class TestConfig(GlobalConfig):
    DATABASE_URL: Optional[str] = "sqlite:///./test.db"
    DB_FORCE_ROLL_BACK: bool = True

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        env_prefix="TEST_",
        case_sensitive=True,
        extra="ignore",
    )


@lru_cache()
def get_config(env_state: str) -> GlobalConfig:
    configs = {
        "dev": DevConfig,
        "prod": ProdConfig,
        "test": TestConfig,
    }
    return configs.get(env_state, GlobalConfig)()


BASE_CONFIG = "test" if not BaseConfig().ENV_STATE else BaseConfig().ENV_STATE
print(f"Loading configuration... ENV_STATE={BASE_CONFIG}")
config = get_config(BASE_CONFIG or "dev")
print(f"Configuration loaded: {config}")
