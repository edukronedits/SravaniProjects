"""
Logging utilities for the Banking FAQ Chatbot.

Configures and provides logging functionality.
"""

import logging
import sys
from typing import Optional
from app.utils.config import settings

def setup_logger(name: str, level: Optional[str] = None) -> logging.Logger:
    """
    Set up a logger with the specified name and level.

    Args:
        name: Logger name.
        level: Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL).

    Returns:
        logging.Logger: Configured logger.
    """
    logger = logging.getLogger(name)

    if level:
        numeric_level = getattr(logging, level.upper(), None)
        if not isinstance(numeric_level, int):
            raise ValueError(f'Invalid log level: {level}')
        logger.setLevel(numeric_level)
    else:
        logger.setLevel(logging.INFO)

    # Avoid duplicate handlers
    if not logger.handlers:
        handler = logging.StreamHandler(sys.stdout)
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)

    return logger

# Global logger instance
logger = setup_logger('banking_faq_chatbot')

def log_request(request_id: str, method: str, path: str, status_code: int):
    """
    Log an API request.

    Args:
        request_id: Unique request identifier.
        method: HTTP method.
        path: Request path.
        status_code: Response status code.
    """
    logger.info(f"Request {request_id}: {method} {path} -> {status_code}")

def log_error(error: Exception, context: Optional[str] = None):
    """
    Log an error with optional context.

    Args:
        error: The exception.
        context: Additional context.
    """
    message = f"Error: {error}"
    if context:
        message += f" (Context: {context})"
    logger.error(message, exc_info=True)

def log_performance(operation: str, duration: float):
    """
    Log performance metrics.

    Args:
        operation: Operation name.
        duration: Duration in seconds.
    """
    logger.info(f"Performance: {operation} took {duration:.2f}s")
