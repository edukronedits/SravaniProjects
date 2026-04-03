"""
Logging utilities for the Customer Churn Prediction application.

Configures and provides logging functionality.
"""

import logging
import sys
from typing import Optional
from src.utils.config import settings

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
            file_handler = logging.FileHandler('logs/churn_prediction.log')
            file_formatter = logging.Formatter(
                '%(asctime)s - %(name)s - %(levelname)s - %(funcName)s:%(lineno)d - %(message)s'
            )
            file_handler.setFormatter(file_formatter)
            logger.addHandler(file_handler)
        except Exception:
            pass  # File logging optional

    return logger

# Global logger instance
logger = setup_logger('churn_prediction')

def log_prediction(customer_id: str, probability: float, prediction: bool):
    """
    Log churn prediction details.

    Args:
        customer_id: Customer identifier.
        probability: Churn probability.
        prediction: Binary prediction.
    """
    logger.info(
        f"Churn prediction for {customer_id}: prob={probability:.3f}, "
        f"prediction={'churn' if prediction else 'retain'}"
    )

def log_training_start(training_id: str, dataset_size: int):
    """
    Log training start.

    Args:
        training_id: Training job identifier.
        dataset_size: Size of training dataset.
    """
    logger.info(f"Training started: {training_id}, dataset size: {dataset_size}")

def log_training_complete(training_id: str, metrics: dict):
    """
    Log training completion.

    Args:
        training_id: Training job identifier.
        metrics: Training metrics.
    """
    accuracy = metrics.get('accuracy', 0)
    logger.info(f"Training completed: {training_id}, accuracy: {accuracy:.3f}")

def log_evaluation(metrics: dict):
    """
    Log model evaluation metrics.

    Args:
        metrics: Evaluation metrics.
    """
    logger.info(f"Model evaluation: {', '.join(f'{k}={v:.3f}' for k, v in metrics.items())}")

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

def log_model_metrics(metrics: dict):
    """
    Log model performance metrics.

    Args:
        metrics: Model metrics.
    """
    logger.info(f"Model metrics: {metrics}")
