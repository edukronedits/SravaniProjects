"""Helper utilities for ML pipeline."""

import os
import pickle
import numpy as np
from typing import Any
from src.utils.logger import get_logger

logger = get_logger(__name__)

def ensure_dirs(paths: list) -> None:
    """Create necessary directories."""
    for path in paths:
        os.makedirs(path, exist_ok=True)
    logger.info(f"Created directories: {paths}")

def save_model(model: Any, path: str) -> None:
    """Save model to disk.

    Args:
        model: Trained model
        path: Save path
    """
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'wb') as f:
        pickle.dump(model, f)
    logger.info(f"Model saved to {path}")

def load_model(path: str) -> Any:
    """Load model from disk.

    Args:
        path: Model path

    Returns:
        Loaded model
    """
    with open(path, 'rb') as f:
        model = pickle.load(f)
    logger.info(f"Model loaded from {path}")
    return model

def safe_divide(a: float, b: float, default: float = 0.0) -> float:
    """Safe division."""
    return a / b if b != 0 else default
