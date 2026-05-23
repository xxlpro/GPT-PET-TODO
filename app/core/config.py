from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Todo API"
    debug: bool = True

    model_config = SettingsConfigDict(env_file=".env")