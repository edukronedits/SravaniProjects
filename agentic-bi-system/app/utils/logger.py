"""
Logging utilities for the Agentic Business Intelligence System.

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
        # Console handler
        console_handler = logging.StreamHandler(sys.stdout)
        console_formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        console_handler.setFormatter(console_formatter)
        logger.addHandler(console_handler)

        # File handler (optional)
        try:
            file_handler = logging.FileHandler('logs/agentic_bi.log')
            file_formatter = logging.Formatter(
                '%(asctime)s - %(name)s - %(levelname)s - %(funcName)s:%(lineno)d - %(message)s'
            )
            file_handler.setFormatter(file_formatter)
            logger.addHandler(file_handler)
        except Exception:
            pass  # File logging optional

    return logger

# Global logger instance
logger = setup_logger('agentic_bi')

def log_query_processing(query: str, processing_time: float, confidence: float):
    """
    Log query processing details.

    Args:
        query: Processed query.
        processing_time: Time taken.
        confidence: Confidence score.
    """
    logger.info(
        f"Query processed: '{query[:50]}...' in {processing_time:.2f}s "
        f"with confidence {confidence:.2f}"
    )

def log_insight_generation(insight_count: int, processing_time: float):
    """
    Log insight generation details.

    Args:
        insight_count: Number of insights generated.
        processing_time: Time taken.
    """
    logger.info(f"Generated {insight_count} insights in {processing_time:.2f}s")

def log_agent_action(agent: str, action: str, result: str):
    """
    Log agent actions.

    Args:
        agent: Agent name.
        action: Action performed.
        result: Action result.
    """
    logger.info(f"Agent {agent}: {action} -> {result}")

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

def log_performance(operation: str, duration: float, metadata: Optional[dict] = None):
    """
    Log performance metrics.

    Args:
        operation: Operation name.
        duration: Duration in seconds.
        metadata: Additional metadata.
    """
    message = f"Performance: {operation} took {duration:.2f}s"
    if metadata:
        message += f" - {metadata}"
    logger.info(message)

def log_data_access(data_source: str, operation: str, record_count: int):
    """
    Log data access operations.

    Args:
        data_source: Data source accessed.
        operation: Operation performed.
        record_count: Number of records affected.
    """
    logger.info(f"Data access: {operation} on {data_source}, {record_count} records")
