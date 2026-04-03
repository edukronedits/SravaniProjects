"""
Configuration utilities for the Customer Churn Prediction application.

Loads and manages application configuration.
"""

import os
from typing import Optional, List, Dict
from pydantic import BaseSettings, Field

class Settings(BaseSettings):
    """
    Application settings loaded from environment variables.
    """

    # API settings
    api_host: str = Field(default="0.0.0.0", env="API_HOST")
    api_port: int = Field(default=8003, env="API_PORT")

    # Model settings
    model_path: str = Field(default="models/churn_model.pkl", env="MODEL_PATH")
    feature_processor_path: str = Field(default="models/feature_processor.pkl", env="FEATURE_PROCESSOR_PATH")
    model_version: str = Field(default="1.0.0", env="MODEL_VERSION")

    # Training settings
    default_test_size: float = Field(default=0.2, env="TEST_SIZE")
    random_state: int = Field(default=42, env="RANDOM_STATE")
    max_training_time: int = Field(default=3600, env="MAX_TRAINING_TIME")  # 1 hour

    # Prediction settings
    max_batch_size: int = Field(default=100, env="MAX_BATCH_SIZE")
    prediction_timeout: float = Field(default=30.0, env="PREDICTION_TIMEOUT")
    confidence_threshold: float = Field(default=0.5, env="CONFIDENCE_THRESHOLD")

    # Evaluation settings
    evaluation_metrics: List[str] = Field(default=["accuracy", "precision", "recall", "f1", "auc"])
    performance_thresholds: Dict[str, float] = Field(default={
        "accuracy": 0.8,
        "precision": 0.75,
        "recall": 0.7,
        "f1": 0.72,
        "auc": 0.8
    })

    # Data settings
    supported_file_formats: List[str] = Field(default=["csv", "json", "parquet"])
    max_file_size: int = Field(default=100 * 1024 * 1024, env="MAX_FILE_SIZE")  # 100MB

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
        required = ["model_path"]
        for req in required:
            if not getattr(settings, req):
                return False

        # Validate ranges
        if not (0 < settings.default_test_size < 1):
            return False

        if settings.max_batch_size <= 0:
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
    return settings.supported_file_formats.copy()

def get_performance_thresholds() -> Dict[str, float]:
    """
    Get performance thresholds.

    Returns:
        Dict with thresholds.
    """
    return settings.performance_thresholds.copy()

def is_file_format_supported(filename: str) -> bool:
    """
    Check if a file format is supported.

    Args:
        filename: Name of the file.

    Returns:
        bool: True if supported.
    """
    from pathlib import Path
    suffix = Path(filename).suffix.lower().lstrip('.')
    return suffix in settings.supported_file_formats
