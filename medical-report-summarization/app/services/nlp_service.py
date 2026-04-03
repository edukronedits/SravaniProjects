"""
NLP Service for text processing and analysis.

This service provides natural language processing utilities for medical text.
"""

import logging
import re
from typing import List, Dict
from app.utils.logger import logger

class NLPService:
    """
    Service for natural language processing tasks.
    """

    def __init__(self):
        self.medical_terms = {
            'bp': 'blood pressure',
            'hr': 'heart rate',
            'temp': 'temperature',
            'wbc': 'white blood cell',
            'rbc': 'red blood cell'
        }

    def normalize_text(self, text: str) -> str:
        """
        Normalize medical text for processing.

        Args:
            text: Input text.

        Returns:
            str: Normalized text.
        """
        try:
            if not text:
                return ""

            # Convert to lowercase
            text = text.lower()

            # Expand abbreviations
            for abbr, full in self.medical_terms.items():
                text = re.sub(r'' + re.escape(abbr) + r'', full, text)

            # Remove extra whitespace
            text = re.sub(r'\s+', ' ', text)

            # Remove non-alphanumeric characters except basic punctuation
            text = re.sub(r'[^a-zA-Z0-9\s.,;:!?()-]', '', text)

            text = text.strip()

            logger.debug(f"Text normalized, length: {len(text)}")
            return text

        except Exception as e:
            logger.error(f"Error normalizing text: {e}", exc_info=True)
            return text

    def extract_medical_entities(self, text: str) -> Dict[str, List[str]]:
        """
        Extract medical entities from text.

        Args:
            text: Input text.

        Returns:
            Dict with extracted entities.
        """
        try:
            entities = {
                'symptoms': [],
                'medications': [],
                'conditions': [],
                'measurements': []
            }

            # Simple pattern-based extraction
            # Symptoms
            symptom_patterns = [r'pain', r'fever', r'cough', r'headache', r'nausea']
            for pattern in symptom_patterns:
                matches = re.findall(pattern, text, re.IGNORECASE)
                entities['symptoms'].extend(matches)

            # Measurements (numbers with units)
            measurement_pattern = r'\d+\.?\d*\s*(mg|ml|mmHg|°[CF])'
            entities['measurements'] = re.findall(measurement_pattern, text)

            # Remove duplicates
            for key in entities:
                entities[key] = list(set(entities[key]))

            logger.debug(f"Extracted entities: {entities}")
            return entities

        except Exception as e:
            logger.error(f"Error extracting entities: {e}", exc_info=True)
            return {'symptoms': [], 'medications': [], 'conditions': [], 'measurements': []}

    def calculate_readability_score(self, text: str) -> float:
        """
        Calculate readability score for medical text.

        Args:
            text: Input text.

        Returns:
            float: Readability score (0-1, higher is better).
        """
        try:
            sentences = re.split(r'[.!?]+', text)
            words = text.split()

            if not sentences or not words:
                return 0.0

            avg_words_per_sentence = len(words) / len(sentences)

            # Simple readability metric (lower is better readability)
            score = max(0, 1 - (avg_words_per_sentence - 10) / 20)

            return round(score, 2)

        except Exception as e:
            logger.error(f"Error calculating readability: {e}", exc_info=True)
            return 0.0

    def split_into_sentences(self, text: str) -> List[str]:
        """
        Split text into sentences.

        Args:
            text: Input text.

        Returns:
            List of sentences.
        """
        try:
            sentences = re.split(r'[.!?]+', text)
            sentences = [s.strip() for s in sentences if s.strip()]
            return sentences
        except Exception as e:
            logger.error(f"Error splitting sentences: {e}", exc_info=True)
            return [text]

    def get_text_statistics(self, text: str) -> Dict[str, int]:
        """
        Get basic statistics about the text.

        Args:
            text: Input text.

        Returns:
            Dict with statistics.
        """
        try:
            sentences = self.split_into_sentences(text)
            words = text.split()

            return {
                'sentence_count': len(sentences),
                'word_count': len(words),
                'character_count': len(text),
                'average_words_per_sentence': len(words) / len(sentences) if sentences else 0
            }
        except Exception as e:
            logger.error(f"Error getting text statistics: {e}", exc_info=True)
            return {'sentence_count': 0, 'word_count': 0, 'character_count': 0, 'average_words_per_sentence': 0}
