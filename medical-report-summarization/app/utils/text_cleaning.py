"""
Text cleaning utilities for medical reports.

Functions for preprocessing and cleaning medical text data.
"""

import re
import logging
from typing import str, List
from app.utils.logger import logger

def clean_text(text: str) -> str:
    """
    Clean and normalize medical text.

    Args:
        text: Raw medical text.

    Returns:
        str: Cleaned text.
    """
    try:
        if not text:
            return ""

        # Remove HTML tags
        text = re.sub(r'<[^>]+>', '', text)

        # Normalize whitespace
        text = re.sub(r'\s+', ' ', text)

        # Remove non-printable characters
        text = ''.join(c for c in text if c.isprintable() or c in '
	')

        # Remove excessive newlines
        text = re.sub(r'
\s*
', '
', text)

        text = text.strip()

        logger.debug(f"Text cleaned, original length: {len(text)}")
        return text

    except Exception as e:
        logger.error(f"Error cleaning text: {e}", exc_info=True)
        return text

def remove_pii(text: str) -> str:
    """
    Remove personally identifiable information from text.

    Args:
        text: Text containing potential PII.

    Returns:
        str: Text with PII removed or masked.
    """
    try:
        # Mask phone numbers
        text = re.sub(r'\d{3}[-.]?\d{3}[-.]?\d{4}', '[PHONE]', text)

        # Mask email addresses
        text = re.sub(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}', '[EMAIL]', text)

        # Mask SSNs
        text = re.sub(r'\d{3}[-]?\d{2}[-]?\d{4}', '[SSN]', text)

        # Mask dates of birth (simple pattern)
        text = re.sub(r'\d{1,2}[/-]\d{1,2}[/-]\d{2,4}', '[DOB]', text)

        logger.debug("PII removed from text")
        return text

    except Exception as e:
        logger.error(f"Error removing PII: {e}", exc_info=True)
        return text

def normalize_medical_terms(text: str) -> str:
    """
    Normalize common medical abbreviations and terms.

    Args:
        text: Medical text with abbreviations.

    Returns:
        str: Text with normalized terms.
    """
    try:
        # Common medical abbreviations
        abbreviations = {
            r'pt': 'patient',
            r'pts': 'patients',
            r'dx': 'diagnosis',
            r'tx': 'treatment',
            r'hx': 'history',
            r'sx': 'symptoms',
            r'px': 'physical exam',
            r'rx': 'prescription'
        }

        for pattern, replacement in abbreviations.items():
            text = re.sub(pattern, replacement, text, flags=re.IGNORECASE)

        logger.debug("Medical terms normalized")
        return text

    except Exception as e:
        logger.error(f"Error normalizing medical terms: {e}", exc_info=True)
        return text

def split_into_sections(text: str) -> dict:
    """
    Split medical report into sections.

    Args:
        text: Full medical report text.

    Returns:
        dict: Dictionary with section names as keys and content as values.
    """
    try:
        sections = {}
        current_section = "general"
        current_content = []

        lines = text.split('
')
        for line in lines:
            line = line.strip()
            if not line:
                continue

            # Check for section headers (simple pattern)
            if re.match(r'^[A-Z\s]{3,}:', line.upper()):
                # Save previous section
                if current_content:
                    sections[current_section] = '
'.join(current_content)

                # Start new section
                current_section = line[:-1].lower().replace(' ', '_')
                current_content = []
            else:
                current_content.append(line)

        # Save last section
        if current_content:
            sections[current_section] = '
'.join(current_content)

        logger.debug(f"Text split into {len(sections)} sections")
        return sections

    except Exception as e:
        logger.error(f"Error splitting into sections: {e}", exc_info=True)
        return {"general": text}

def extract_key_phrases(text: str, max_phrases: int = 10) -> List[str]:
    """
    Extract key phrases from medical text.

    Args:
        text: Medical text.
        max_phrases: Maximum number of phrases to extract.

    Returns:
        List[str]: List of key phrases.
    """
    try:
        # Simple extraction based on noun phrases and medical terms
        words = re.findall(r'[a-zA-Z]{3,}', text.lower())

        # Filter for potential medical terms
        medical_indicators = ['pain', 'fever', 'blood', 'heart', 'lung', 'test', 'result', 'treatment']

        phrases = []
        for i, word in enumerate(words):
            if word in medical_indicators:
                # Get surrounding words
                start = max(0, i-1)
                end = min(len(words), i+3)
                phrase = ' '.join(words[start:end])
                if phrase not in phrases:
                    phrases.append(phrase)

            if len(phrases) >= max_phrases:
                break

        logger.debug(f"Extracted {len(phrases)} key phrases")
        return phrases

    except Exception as e:
        logger.error(f"Error extracting key phrases: {e}", exc_info=True)
        return []
