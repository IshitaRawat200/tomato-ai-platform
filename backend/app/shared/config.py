from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parents[2]

class Settings(BaseSettings):

    # Application
    APP_NAME: str = "Tomato AI Platform"
    APP_ENV: str = "development"
    DEBUG: bool = False

    # Services
    GATEWAY_HOST: str = "0.0.0.0"
    GATEWAY_PORT: int = 8000
    CONTROL_PLANE_PORT: int = 8001

    # Providers
    GROQ_API_KEY: str = ""
    GEMINI_API_KEY: str = ""

    GROQ_BASE_URL: str = "https://api.groq.com/openai/v1"

    GEMINI_BASE_URL: str = (
        "https://generativelanguage.googleapis.com/v1beta/openai/"
    )

    GROQ_MODEL: str = "llama-3.3-70b-versatile"
    GEMINI_MODEL: str = "gemini-2.5-flash"

    # Database
    DATABASE_URL: str
    REDIS_URL: str

    # Resilience
    REQUEST_TIMEOUT: int = 30
    MAX_RETRIES: int = 2
    CIRCUIT_BREAKER_THRESHOLD: int = 3
    CIRCUIT_BREAKER_COOLDOWN: int = 30

    # Semantic Cache
    CACHE_SIMILARITY_THRESHOLD: float = 0.95
    CACHE_TTL: int = 3600

    # Test Hooks
    ENABLE_TEST_HOOKS: bool = False

    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

@lru_cache
def get_settings() -> Settings:
    return Settings()

settings = get_settings()