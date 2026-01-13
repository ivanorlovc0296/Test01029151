from enum import Enum
from typing import Optional
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class ScanMode(str, Enum):
    """Scan mode enumeration"""
    FAST = "fast"
    NORMAL = "normal"
    DEEP = "deep"


class ScanConfig:
    """Configuration for scanning operations"""

    def __init__(
        self,
        mode: ScanMode = ScanMode.NORMAL,
        timeout: int = 30,
        retries: int = 3,
        **kwargs
    ):
        self.mode = mode
        self.timeout = timeout
        self.retries = retries
        self.__dict__.update(kwargs)


class Settings(BaseSettings):
    """Application settings loaded from environment variables"""

    # Bot configuration
    crypto_bot_token: str = Field(
        default="",
        description="Crypto bot token for authentication"
    )

    # API configuration
    api_key: Optional[str] = Field(
        default=None,
        description="API key for external services"
    )

    api_url: str = Field(
        default="https://api.example.com",
        description="API base URL"
    )

    # Scan configuration
    scan_mode: str = Field(
        default="normal",
        description="Default scan mode"
    )

    scan_timeout: int = Field(
        default=30,
        description="Scan timeout in seconds"
    )

    # Database configuration
    database_url: Optional[str] = Field(
        default=None,
        description="Database connection URL"
    )

    # Application configuration
    debug: bool = Field(
        default=False,
        description="Enable debug mode"
    )

    log_level: str = Field(
        default="INFO",
        description="Logging level"
    )

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore"  # Changed from 'forbid' to 'ignore' to allow extra fields
    )


# Initialize settings instance
settings = Settings()
