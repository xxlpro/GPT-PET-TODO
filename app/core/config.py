from dotenv import load_dotenv
from pydantic_settings import BaseSettings, SettingsConfigDict


load_dotenv(override=True)


class Settings(BaseSettings):
    app_name: str = "Todo API"
    debug: bool = True

    model_config = SettingsConfigDict(env_file=".env")


settings = Settings()
