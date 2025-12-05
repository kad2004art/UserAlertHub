import os
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    BASE_DIR: str = os.path.abspath(os.path.join(os.path.dirname(__file__)))
    BOT_TOKEN: str
    WEBHOOK_URL: str
    APP_2_URL: str
    TG_ID: int
    WEBHOOK_PATH: str = '/webhook/'

    model_config = SettingsConfigDict(env_file=f"{BASE_DIR}/.env")


# Obtaining parameters for loading environment variables
settings = Settings()