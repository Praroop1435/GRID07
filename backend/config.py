from pydantic_settings import BaseSettings, SettingsConfigDict
import os

class Settings(BaseSettings):
    groq_api_key: str = "dummy_key_if_not_set"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()
