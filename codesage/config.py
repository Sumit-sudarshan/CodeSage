from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional

class Settings(BaseSettings):
    # LLM Providers
    anthropic_api_key: str = ""

    # GitHub
    github_token: str = ""

    # PostgreSQL + PGVector
    database_url: str = "postgresql+asyncpg://codesage:codesage@localhost:5432/codesage"

    # Observability
    otel_exporter_otlp_endpoint: str = "http://localhost:4317"
    otel_service_name: str = "codesage"

    # Optional: Web search
    tavily_api_key: Optional[str] = None

    # Agent Behavior
    max_retry_iterations: int = 5
    max_replan_cycles: int = 2
    test_timeout_seconds: int = 60

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

settings = Settings()
