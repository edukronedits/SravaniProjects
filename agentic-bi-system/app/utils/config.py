"""
Configuration utilities for the Agentic Business Intelligence System.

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
    api_port: int = Field(default=8002, env="API_PORT")

    # Agent settings
    max_agent_iterations: int = Field(default=5, env="MAX_AGENT_ITERATIONS")
    agent_timeout: float = Field(default=300.0, env="AGENT_TIMEOUT")
    confidence_threshold: float = Field(default=0.7, env="CONFIDENCE_THRESHOLD")

    # Database settings
    database_url: str = Field(default="sqlite:///business_intelligence.db", env="DATABASE_URL")
    max_connections: int = Field(default=10, env="MAX_DB_CONNECTIONS")

    # Vector search settings
    embedding_dimension: int = Field(default=384, env="EMBEDDING_DIMENSION")
    similarity_threshold: float = Field(default=0.8, env="SIMILARITY_THRESHOLD")

    # Query processing settings
    max_query_length: int = Field(default=1000, env="MAX_QUERY_LENGTH")
    max_results: int = Field(default=100, env="MAX_RESULTS")
    query_timeout: float = Field(default=30.0, env="QUERY_TIMEOUT")

    # Insight generation settings
    max_insights: int = Field(default=20, env="MAX_INSIGHTS")
    insight_types: List[str] = Field(default=["trend", "anomaly", "correlation", "prediction"])

    # Report settings
    supported_formats: List[str] = Field(default=["pdf", "docx", "html"])
    max_report_sections: int = Field(default=10, env="MAX_REPORT_SECTIONS")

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
        required = ["database_url"]
        for req in required:
            if not getattr(settings, req):
                return False

        # Validate ranges
        if not (0 < settings.confidence_threshold <= 1):
            return False

        if settings.max_agent_iterations <= 0:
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
    Get list of supported report formats.

    Returns:
        List[str]: Supported formats.
    """
    return settings.supported_formats.copy()

def get_insight_types() -> List[str]:
    """
    Get list of supported insight types.

    Returns:
        List[str]: Supported insight types.
    """
    return settings.insight_types.copy()

def is_query_valid(query: str) -> bool:
    """
    Validate a query string.

    Args:
        query: Query to validate.

    Returns:
        bool: True if valid.
    """
    try:
        if not query or not query.strip():
            return False

        if len(query) > settings.max_query_length:
            return False

        return True
    except Exception:
        return False
