from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    # Database
    DATABASE_URL: str = "postgresql://smart_iv_user:smart123@localhost:5432/smart_iv_db"
    REDIS_URL: str = "redis://localhost:6379"
    .
    # JWT
    SECRET_KEY: str = "your-secret-key-change-this-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    .
    # MQTT
    MQTT_BROKER_HOST: str = "localhost"
    MQTT_BROKER_PORT: int = 1883
    .
    # API
    API_V1_PREFIX: str = "/api/v1"
    PROJECT_NAME: str = "Smart IV Fluid System"
    DEBUG: bool = True
    .
    class Config:
        env_file = ".env"

settings = Settings()
