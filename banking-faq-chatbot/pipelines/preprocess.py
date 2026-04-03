"""
Preprocessing pipeline for FAQ data.

Cleans and prepares FAQ data for indexing.
"""

import re
import logging
from typing import List, str
from app.utils.logger import logger

def clean_faq_text(text: str) -> str:
    """
    Clean FAQ text by removing noise and normalizing.

    Args:
        text: Raw FAQ text.

    Returns:
        str: Cleaned text.
    """
    try:
        # Convert to lowercase
        text = text.lower()

        # Remove special characters but keep spaces and alphanumeric
        text = re.sub(r'[^a-zA-Z0-9\s]', '', text)

        # Remove extra whitespace
        text = ' '.join(text.split())

        logger.debug(f"Cleaned text: {text[:50]}...")
        return text
    except Exception as e:
        logger.error(f"Error cleaning text: {e}", exc_info=True)
        return text

def split_faq_into_qa_pairs(content: str) -> List[dict]:
    """
    Split FAQ content into question-answer pairs.

    Args:
        content: Raw FAQ content.

    Returns:
        List[dict]: List of Q&A pairs.
    """
    try:
        # Simple splitting logic - assumes Q: and A: markers
        pairs = []
        sections = content.split('Q:')

        for section in sections[1:]:  # Skip first empty part
            if 'A:' in section:
                q_part, a_part = section.split('A:', 1)
                question = q_part.strip()
                answer = a_part.strip()
                pairs.append({'question': question, 'answer': answer})

        logger.info(f"Extracted {len(pairs)} Q&A pairs")
        return pairs
    except Exception as e:
        logger.error(f"Error splitting FAQ content: {e}", exc_info=True)
        return []

def validate_faq_pair(pair: dict) -> bool:
    """
    Validate a Q&A pair.

    Args:
        pair: Q&A pair dictionary.

    Returns:
        bool: True if valid.
    """
    required_keys = ['question', 'answer']
    for key in required_keys:
        if key not in pair or not pair[key].strip():
            return False
    return len(pair['question']) > 5 and len(pair['answer']) > 10

def preprocess_faq_batch(faqs: List[str]) -> List[str]:
    """
    Preprocess a batch of FAQ texts.

    Args:
        faqs: List of raw FAQ texts.

    Returns:
        List[str]: List of cleaned FAQ texts.
    """
    try:
        cleaned = []
        for faq in faqs:
            cleaned_faq = clean_faq_text(faq)
            if cleaned_faq:
                cleaned.append(cleaned_faq)

        logger.info(f"Preprocessed {len(cleaned)} FAQ texts")
        return cleaned
    except Exception as e:
        logger.error(f"Error preprocessing FAQ batch: {e}", exc_info=True)
        return []

def extract_keywords(text: str, max_keywords: int = 5) -> List[str]:
    """
    Extract keywords from text.

    Args:
        text: Input text.
        max_keywords: Maximum number of keywords.

    Returns:
        List[str]: List of keywords.
    """
    try:
        # Simple keyword extraction - split and filter
        words = text.split()
        keywords = [word for word in words if len(word) > 3][:max_keywords]
        return keywords
    except Exception as e:
        logger.error(f"Error extracting keywords: {e}", exc_info=True)
        return []
