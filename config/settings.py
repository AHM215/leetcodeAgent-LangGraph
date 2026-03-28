"""
Application settings with environment-based configuration.

This module provides secure configuration management using pydantic-settings.
All sensitive values (credentials) must be provided via environment variables.
"""

from pydantic import Field, validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    Application settings loaded from environment variables and .env file.

    Required environment variables:
    - LEETCODE_SESSION: LeetCode authentication session token
    - LEETCODE_CSRFTOKEN: LeetCode CSRF token

    Optional environment variables have sensible defaults.
    """

    # Required credentials (no defaults - must be provided via environment)
    leetcode_session: str = Field(..., description="LeetCode session token from browser cookies")
    csrftoken: str = Field(
        ..., alias="LEETCODE_CSRFTOKEN", description="LeetCode CSRF token from browser cookies"
    )

    # Solver settings with defaults
    max_attempts: int = Field(
        default=3, ge=1, le=10, description="Maximum code generation retry attempts"
    )
    default_language: str = Field(
        default="cpp", description="Default programming language for solutions"
    )
    output_dir: str = Field(
        default="leetcode_solutions", description="Directory for saving solution files"
    )

    # LLM settings with defaults
    model_name: str = Field(
        default="ollama/qwen3:4b", description="LLM model identifier for Ollama"
    )
    temperature: float = Field(
        default=0.1, ge=0.0, le=2.0, description="LLM temperature for code generation"
    )

    # Checkpoint settings with defaults
    use_checkpoints: bool = Field(default=True, description="Enable LangGraph checkpointing")
    checkpoint_db: str = Field(
        default="./checkpoints/leetcode.db", description="SQLite database path for checkpoints"
    )

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",  # Ignore unknown environment variables
    )

    @validator("default_language")
    def validate_language(cls, v):
        """Validate that the default language is supported by LeetCode."""
        supported_languages = {
            "cpp",
            "java",
            "python",
            "python3",
            "c",
            "csharp",
            "javascript",
            "typescript",
            "php",
            "swift",
            "kotlin",
            "dart",
            "golang",
            "ruby",
            "scala",
            "rust",
            "racket",
            "erlang",
            "elixir",
        }
        if v not in supported_languages:
            raise ValueError(f"Unsupported language: {v}. Must be one of {supported_languages}")
        return v


# Singleton settings instance
# This will raise ValidationError if required environment variables are missing
settings = Settings()
