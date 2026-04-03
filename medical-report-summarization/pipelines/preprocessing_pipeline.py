"""
Preprocessing pipeline for medical reports.

Cleans and prepares medical report text for summarization.
"""

import logging
from typing import str, dict
from app.utils.text_cleaning import clean_text, remove_pii, normalize_medical_terms
from app.services.nlp_service import nlp_service
from app.utils.logger import logger

def preprocess_report(text: str) -> str:
    """
    Preprocess a single medical report.

    Args:
        text: Raw medical report text.

    Returns:
        str: Preprocessed text.
    """
    try:
        if not text:
            return ""

        # Clean text
        cleaned = clean_text(text)

        # Remove PII
        cleaned = remove_pii(cleaned)

        # Normalize medical terms
        cleaned = normalize_medical_terms(cleaned)

        # Normalize with NLP service
        cleaned = nlp_service.normalize_text(cleaned)

        logger.debug(f"Report preprocessed: {len(cleaned)} characters")
        return cleaned

    except Exception as e:
        logger.error(f"Error preprocessing report: {e}", exc_info=True)
        return text

def preprocess_batch(reports: list) -> list:
    """
    Preprocess multiple reports.

    Args:
        reports: List of raw report texts.

    Returns:
        list: List of preprocessed texts.
    """
    try:
        preprocessed = []
        for report in reports:
            processed = preprocess_report(report)
            preprocessed.append(processed)

        logger.info(f"Batch preprocessing completed: {len(preprocessed)} reports")
        return preprocessed

    except Exception as e:
        logger.error(f"Error in batch preprocessing: {e}", exc_info=True)
        return reports

def extract_report_features(text: str) -> dict:
    """
    Extract features from a medical report.

    Args:
        text: Preprocessed report text.

    Returns:
        dict: Extracted features.
    """
    try:
        features = {}

        # Basic text statistics
        features.update(nlp_service.get_text_statistics(text))

        # Medical entities
        features['entities'] = nlp_service.extract_medical_entities(text)

        # Readability score
        features['readability_score'] = nlp_service.calculate_readability_score(text)

        # Key phrases
        from app.utils.text_cleaning import extract_key_phrases
        features['key_phrases'] = extract_key_phrases(text)

        logger.debug(f"Features extracted: {len(features)} feature types")
        return features

    except Exception as e:
        logger.error(f"Error extracting features: {e}", exc_info=True)
        return {}

def validate_preprocessed_text(text: str) -> bool:
    """
    Validate preprocessed text quality.

    Args:
        text: Preprocessed text.

    Returns:
        bool: True if text passes validation.
    """
    try:
        if not text or len(text) < 20:
            return False

        # Check for excessive special characters
        special_chars = sum(1 for c in text if not (c.isalnum() or c.isspace() or c in '.,;:!?()-'))
        if special_chars / len(text) > 0.1:
            return False

        # Check for reasonable word count
        words = text.split()
        if len(words) < 5:
            return False

        return True

    except Exception as e:
        logger.error(f"Error validating preprocessed text: {e}", exc_info=True)
        return False

def get_preprocessing_stats(original_text: str, processed_text: str) -> dict:
    """
    Get statistics about the preprocessing operation.

    Args:
        original_text: Original text.
        processed_text: Processed text.

    Returns:
        dict: Preprocessing statistics.
    """
    try:
        stats = {
            "original_length": len(original_text),
            "processed_length": len(processed_text),
            "compression_ratio": len(processed_text) / len(original_text) if original_text else 0,
            "words_removed": len(original_text.split()) - len(processed_text.split())
        }

        logger.debug(f"Preprocessing stats: {stats}")
        return stats

    except Exception as e:
        logger.error(f"Error calculating preprocessing stats: {e}", exc_info=True)
        return {}
