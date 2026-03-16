from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # Database
    database_url: str = "sqlite:///./peblo.db"

    # LLM
    # Default to `groq` (free provider / mock). Set LLM_PROVIDER to `openai` to use OpenAI.
    llm_provider: str = "groq"
    llm_api_key: str | None = None
    openai_model: str = "gpt-4.1-mini"

    # Ingestion
    upload_dir: str = "data/uploads"

    # Chunking
    chunk_min_words: int = 200
    chunk_max_words: int = 400

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
    )


settings = Settings()
