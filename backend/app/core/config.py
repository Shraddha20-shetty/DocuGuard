"""Centralized application settings loaded from environment variables."""

from pathlib import Path

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy.engine import URL

_ENV_FILE = Path(__file__).resolve().parents[2] / ".env"


class Settings(BaseSettings):
    """Application configuration with environment-variable overrides.

    Variables prefixed with ``DOCUGUARD_`` override the corresponding defaults.
    The backend ``.env`` file is loaded from its absolute path, and
    environment-variable names are matched without regard to case.
    """

    app_name: str = "DocuGuard API"
    app_version: str = "0.1.0"
    environment: str = "development"
    debug: bool = False
    db_host: str = "localhost"
    db_port: int = 5432
    db_name: str = "docuguard"
    db_user: str = "docuguard_app"
    db_password: SecretStr | None = None

    model_config = SettingsConfigDict(
        env_prefix="DOCUGUARD_",
        case_sensitive=False,
        env_file=_ENV_FILE,
    )

    @property
    def database_url(self) -> URL:
        """Build the PostgreSQL URL when requested, requiring a configured password."""
        if self.db_password is None or not self.db_password.get_secret_value():
            raise ValueError(
                "Database password is not configured; set DOCUGUARD_DB_PASSWORD."
            )

        return URL.create(
            drivername="postgresql+psycopg",
            username=self.db_user,
            password=self.db_password.get_secret_value(),
            host=self.db_host,
            port=self.db_port,
            database=self.db_name,
        )


settings = Settings()
