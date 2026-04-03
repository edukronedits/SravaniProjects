"""
Logging utilities for the Medical Report Summarization application.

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
            file_handler = logging.FileHandler('logs/medical_report_summarization.log')
            file_formatter = logging.Formatter(
                '%(asctime)s - %(name)s - %(levelname)s - %(funcName)s:%(lineno)d - %(message)s'
            )
            file_handler.setFormatter(file_formatter)
            logger.addHandler(file_handler)
        except Exception:
            pass  # File logging optional

    return logger

# Global logger instance
logger = setup_logger('medical_report_summarization')

def log_request(request_id: str, endpoint: str, processing_time: float):
    """
    Log an API request.

    Args:
        request_id: Unique request identifier.
        endpoint: API endpoint called.
        processing_time: Time taken to process request.
    """
    logger.info(f"Request {request_id}: {endpoint} processed in {processing_time:.2f}s")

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

def log_summary_generation(text_length: int, summary_length: int, confidence: float):
    """
    Log summary generation details.

    Args:
        text_length: Length of original text.
        summary_length: Length of summary.
        confidence: Confidence score.
    """
    compression_ratio = summary_length / text_length if text_length > 0 else 0
    logger.info(
        f"Summary generated: original={text_length}, summary={summary_length}, "
        f"compression={compression_ratio:.2f}, confidence={confidence:.2f}"
    )

def log_evaluation(scores: dict):
    """
    Log evaluation scores.

    Args:
        scores: Dictionary of evaluation scores.
    """
    score_str = ", ".join(f"{k}={v:.2f}" for k, v in scores.items())
    logger.info(f"Evaluation scores: {score_str}")
