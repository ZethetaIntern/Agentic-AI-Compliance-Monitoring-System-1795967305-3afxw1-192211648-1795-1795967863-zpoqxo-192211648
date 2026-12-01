from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_env: str = "development"
    database_url: str = "sqlite:///./compliance.db"
    api_prefix: str = "/api/v1"
    cors_origins: str = "http://localhost:5173"
    llm_provider: str = "gemini"
    gemini_api_key: str = ""
    gemini_model: str = "gemini-3.8-flash"
    llm_timeout_seconds: int = 60
    llm_max_retries: int = 2
    agent_timeout_seconds: int = 60
    max_upload_mb: int = 10
    demo_mode: bool = True
    regulatory_allowed_domains: str = ""
    api_viewer_token: str = ""
    api_reviewer_token: str = ""
    api_admin_token: str = ""
    api_rate_limit_per_minute: int = 120
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    @property
    def llm_available(self) -> bool:
        return self.llm_provider == "gemini" and bool(self.gemini_api_key)

    @property
    def sqlalchemy_database_url(self) -> str:
        """Normalize Render's standard PostgreSQL URL to the installed psycopg 3 driver."""
        if self.database_url.startswith("postgres://"):
            return self.database_url.replace("postgres://", "postgresql+psycopg://", 1)
        if self.database_url.startswith("postgresql://"):
            return self.database_url.replace("postgresql://", "postgresql+psycopg://", 1)
        return self.database_url


@lru_cache
def get_settings() -> Settings:
    return Settings()
