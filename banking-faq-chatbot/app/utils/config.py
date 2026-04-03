"""
Configuration utilities for the Banking FAQ Chatbot.

Loads and manages application configuration.
"""

import os
from typing import Optional
from pydantic import BaseSettings, Field

class Settings(BaseSettings):
    """
    Application settings loaded from environment variables.
    """

    # Vector store settings
    vector_store_path: str = Field(default="vector_store/index.faiss", env="VECTOR_STORE_PATH")

    # LLM settings
    llm_model: str = Field(default="gpt-3.5-turbo", env="LLM_MODEL")
    llm_api_key: Optional[str] = Field(default=None, env="OPENAI_API_KEY")
    llm_max_tokens: int = Field(default=500, env="LLM_MAX_TOKENS")
    llm_temperature: float = Field(default=0.7, env="LLM_TEMPERATURE")

    # API settings
    api_host: str = Field(default="0.0.0.0", env="API_HOST")
    api_port: int = Field(default=8000, env="API_PORT")

    # Database settings (placeholder)
    db_url: Optional[str] = Field(default=None, env="DATABASE_URL")

    # Logging settings
    log_level: str = Field(default="INFO", env="LOG_LEVEL")

    # Security settings
    secret_key: str = Field(default="your-secret-key", env="SECRET_KEY")
    jwt_expiration_hours: int = Field(default=24, env="JWT_EXPIRATION_HOURS")

    class Config:
        env_file = ".env"
        case_sensitive = False

# Global settings instance
settings = Settings()

def get_settings() -> Settings:
    """
    Get the current settings instance.

    Returns:
        Settings: Application settings.
    """
    return settings

def reload_settings():
    """
    Reload settings from environment.

    This can be useful for dynamic configuration updates.
    """
    global settings
    settings = Settings()

def validate_settings() -> bool:
    """
    Validate that all required settings are present.

    Returns:
        bool: True if settings are valid.
    """
    required = ["vector_store_path", "llm_model"]
    for req in required:
        if not getattr(settings, req):
            return False
    return True

def print_settings():
    """
    Print current settings (without sensitive data).

    Useful for debugging.
    """
    safe_settings = settings.dict()
    # Remove sensitive fields
    safe_settings.pop("llm_api_key", None)
    safe_settings.pop("secret_key", None)
    print("Current settings:")
    for key, value in safe_settings.items():
        print(f"  {key}: {value}")
