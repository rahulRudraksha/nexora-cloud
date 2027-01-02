from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


# Resolve the backend directory independently of the current working directory.
BASE_DIR = Path(__file__).resolve().parents[2]


# Centralized application configuration.
class Settings(BaseSettings):

    APP_NAME: str = "Nexora Cloud"
    APP_VERSION: str = "0.1.0"
    APP_ENV: str = "development"
    API_PREFIX: str = "/api/v1"
    # Jina API key for generating document and query embeddings.
    JINA_API_KEY: str
    # Groq API key for hosted language model access.
    GROQ_API_KEY: str   

    # PostgreSQL connection URL loaded from the .env file.
    DATABASE_URL: str

    # Load environment variables from the backend directory.
    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

    # JWT settings used to sign and validate access tokens.
    JWT_SECRET_KEY: str
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30


# Create one reusable settings instance.
settings = Settings()