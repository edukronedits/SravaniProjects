"""
Configuration utilities for the Medical Report Summarization application.

Loads and manages application configuration.
"""

import os
from typing import Optional, List
from pydantic import BaseSettings, Field

class Settings(BaseSettings):
    """
    Application settings loaded from environment variables.
    """

    # API settings
    api_host: str = Field(default="0.0.0.0", env="API_HOST")
    api_port: int = Field(default=8001, env="API_PORT")

    # Model settings
    model_name: str = Field(default="gpt-3.5-turbo", env="MODEL_NAME")
    model_api_key: Optional[str] = Field(default=None, env="OPENAI_API_KEY")
    max_tokens: int = Field(default=500, env="MAX_TOKENS")
    temperature: float = Field(default=0.7, env="TEMPERATURE")

    # Processing settings
    max_text_length: int = Field(default=10000, env="MAX_TEXT_LENGTH")
    max_batch_size: int = Field(default=10, env="MAX_BATCH_SIZE")
    supported_file_types: List[str] = Field(default=[".txt", ".pdf", ".jpg", ".jpeg", ".png"])

    # OCR settings
    ocr_enabled: bool = Field(default=True, env="OCR_ENABLED")
    ocr_max_image_size: int = Field(default=3000, env="OCR_MAX_IMAGE_SIZE")

    # Evaluation settings
    evaluation_threshold: float = Field(default=0.6, env="EVALUATION_THRESHOLD")
    enable_detailed_metrics: bool = Field(default=True, env="ENABLE_DETAILED_METRICS")

    # Logging settings
    log_level: str = Field(default="INFO", env="LOG_LEVEL")
    log_to_file: bool = Field(default=True, env="LOG_TO_FILE")

    # Security settings
    enable_auth: bool = Field(default=False, env="ENABLE_AUTH")
    jwt_secret: str = Field(default="your-jwt-secret", env="JWT_SECRET")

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
    Validate that all required settings are present and valid.

    Returns:
        bool: True if settings are valid.
    """
    try:
        # Check required settings
        required = ["model_name"]
        for req in required:
            if not getattr(settings, req):
                return False

        # Validate ranges
        if not (0 < settings.temperature <= 1):
            return False

        if settings.max_text_length <= 0:
            return False

        return True
    except Exception:
        return False

def print_settings():
    """
    Print current settings (without sensitive data).

    Useful for debugging.
    """
    safe_settings = settings.dict()
    # Remove sensitive fields
    safe_settings.pop("model_api_key", None)
    safe_settings.pop("jwt_secret", None)
    print("Current settings:")
    for key, value in safe_settings.items():
        print(f"  {key}: {value}")

def get_supported_formats() -> List[str]:
    """
    Get list of supported file formats.

    Returns:
        List[str]: Supported formats.
    """
    return settings.supported_file_types.copy()

def is_file_type_supported(filename: str) -> bool:
    """
    Check if a file type is supported.

    Args:
        filename: Name of the file.

    Returns:
        bool: True if supported.
    """
    from pathlib import Path
    suffix = Path(filename).suffix.lower()
    return suffix in settings.supported_file_types
