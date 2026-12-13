"""Centralized application settings loaded from environment variables."""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application configuration with environment-variable overrides.

    Variables prefixed with ``DOCUGUARD_`` override the corresponding defaults.
    Environment-variable names are matched without regard to case.
    """

    app_name: str = "DocuGuard API"
    app_version: str = "0.1.0"
    environment: str = "development"
    debug: bool = False

    model_config = SettingsConfigDict(
        env_prefix="DOCUGUARD_",
        case_sensitive=False,
    )


settings = Settings()
