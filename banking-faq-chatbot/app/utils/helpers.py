"""
Helper utilities for the Banking FAQ Chatbot.

Common utility functions used across the application.
"""

import re
import hashlib
from typing import str, Optional
from datetime import datetime

def sanitize_input(text: str) -> str:
    """
    Sanitize user input by removing potentially harmful content.

    Args:
        text: Input text.

    Returns:
        str: Sanitized text.
    """
    # Remove HTML tags
    text = re.sub(r'<[^>]+>', '', text)
    # Remove extra whitespace
    text = ' '.join(text.split())
    return text.strip()

def generate_session_id() -> str:
    """
    Generate a unique session ID.

    Returns:
        str: Unique session identifier.
    """
    timestamp = datetime.utcnow().isoformat()
    hash_obj = hashlib.sha256(timestamp.encode())
    return hash_obj.hexdigest()[:16]

def truncate_text(text: str, max_length: int = 500) -> str:
    """
    Truncate text to a maximum length.

    Args:
        text: Text to truncate.
        max_length: Maximum length.

    Returns:
        str: Truncated text.
    """
    if len(text) <= max_length:
        return text
    return text[:max_length - 3] + "..."

def calculate_confidence_score(similarity_scores: list) -> float:
    """
    Calculate a confidence score from similarity scores.

    Args:
        similarity_scores: List of similarity scores.

    Returns:
        float: Confidence score between 0 and 1.
    """
    if not similarity_scores:
        return 0.0
    # Simple average for now
    return sum(similarity_scores) / len(similarity_scores)

def format_timestamp(dt: datetime) -> str:
    """
    Format a datetime object as ISO string.

    Args:
        dt: Datetime object.

    Returns:
        str: ISO formatted string.
    """
    return dt.isoformat() + "Z"

def is_valid_email(email: str) -> bool:
    """
    Validate an email address.

    Args:
        email: Email address.

    Returns:
        bool: True if valid.
    """
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def mask_sensitive_data(text: str) -> str:
    """
    Mask sensitive data in text (e.g., account numbers).

    Args:
        text: Text to mask.

    Returns:
        str: Masked text.
    """
    # Mask potential account numbers (simple pattern)
    text = re.sub(r'\d{10,16}', '****', text)
    return text

def retry_operation(func, max_retries: int = 3, delay: float = 1.0):
    """
    Retry an operation with exponential backoff.

    Args:
        func: Function to retry.
        max_retries: Maximum number of retries.
        delay: Initial delay between retries.

    Returns:
        Result of the function.
    """
    import time
    for attempt in range(max_retries + 1):
        try:
            return func()
        except Exception as e:
            if attempt == max_retries:
                raise e
            time.sleep(delay * (2 ** attempt))
