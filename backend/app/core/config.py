from functools import lru_cache
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "Digital Signage API"
    env: str = "development"
    database_url: str = "sqlite:///./digital_signage.db"
    jwt_secret_key: str = "change_me"
    jwt_algorithm: str = "HS256"
    token_expire_minutes: int = 60
    media_root: str = "./media"
    default_fallback_asset: str = "fallback/default.jpg"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


@lru_cache
def get_settings() -> Settings:
    return Settings()
