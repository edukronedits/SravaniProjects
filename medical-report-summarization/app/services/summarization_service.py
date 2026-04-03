"""
Summarization Service for generating medical report summaries.

This service uses NLP and AI to create concise summaries of medical reports.
"""

import logging
from typing import List
from app.services.nlp_service import nlp_service
from app.utils.logger import logger

class SummarizationService:
    """
    Service for generating summaries of medical reports.
    """

    def __init__(self):
        self.max_summary_length = 300  # characters
        self.min_sentences = 2
        self.max_sentences = 4

    def summarize(self, text: str) -> str:
        """
        Generate a summary of the medical report.

        Args:
            text: The full medical report text.

        Returns:
            str: A concise summary.
        """
        try:
            if not text or not text.strip():
                return "No text provided for summarization."

            # Normalize text
            normalized_text = nlp_service.normalize_text(text)

            # Split into sentences
            sentences = nlp_service.split_into_sentences(normalized_text)

            if not sentences:
                return "Unable to process text into sentences."

            # Select key sentences
            key_sentences = self._select_key_sentences(sentences)

            # Combine into summary
            summary = ' '.join(key_sentences)

            # Ensure proper punctuation
            if not summary.endswith('.'):
                summary += '.'

            # Truncate if too long
            if len(summary) > self.max_summary_length:
                summary = summary[:self.max_summary_length - 3] + '...'

            logger.info(f"Summary generated, length: {len(summary)}")
            return summary

        except Exception as e:
            logger.error(f"Error generating summary: {e}", exc_info=True)
            return "Error occurred during summarization."

    def _select_key_sentences(self, sentences: List[str]) -> List[str]:
        """
        Select the most important sentences for the summary.

        Args:
            sentences: List of sentences from the report.

        Returns:
            List of selected sentences.
        """
        try:
            if len(sentences) <= self.max_sentences:
                return sentences

            # Simple selection based on position and length
            # In production, use more sophisticated methods like TF-IDF or ML models

            # Prefer first and last sentences
            selected = []

            # Always include first sentence
            selected.append(sentences[0])

            # Include middle sentences if available
            middle_start = max(1, len(sentences) // 4)
            middle_end = min(len(sentences) - 1, 3 * len(sentences) // 4)

            for i in range(middle_start, middle_end + 1):
                if len(selected) < self.max_sentences - 1:  # Save room for last sentence
                    selected.append(sentences[i])

            # Include last sentence if different from first
            if len(sentences) > 1 and sentences[-1] != sentences[0]:
                selected.append(sentences[-1])

            return selected[:self.max_sentences]

        except Exception as e:
            logger.error(f"Error selecting key sentences: {e}", exc_info=True)
            return sentences[:self.min_sentences] if sentences else []

    def summarize_with_entities(self, text: str) -> dict:
        """
        Generate a summary with extracted medical entities.

        Args:
            text: The medical report text.

        Returns:
            Dict with summary and entities.
        """
        try:
            summary = self.summarize(text)
            entities = nlp_service.extract_medical_entities(text)

            return {
                'summary': summary,
                'entities': entities,
                'readability_score': nlp_service.calculate_readability_score(text)
            }

        except Exception as e:
            logger.error(f"Error generating summary with entities: {e}", exc_info=True)
            return {
                'summary': 'Error generating summary',
                'entities': {},
                'readability_score': 0.0
            }

    def get_summary_statistics(self, original_text: str, summary: str) -> dict:
        """
        Get statistics comparing original text and summary.

        Args:
            original_text: Original report text.
            summary: Generated summary.

        Returns:
            Dict with statistics.
        """
        try:
            orig_stats = nlp_service.get_text_statistics(original_text)
            summary_stats = nlp_service.get_text_statistics(summary)

            compression_ratio = summary_stats['character_count'] / orig_stats['character_count'] if orig_stats['character_count'] > 0 else 0

            return {
                'original': orig_stats,
                'summary': summary_stats,
                'compression_ratio': round(compression_ratio, 3)
            }

        except Exception as e:
            logger.error(f"Error calculating summary statistics: {e}", exc_info=True)
            return {'error': 'Unable to calculate statistics'}
