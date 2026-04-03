"""
Guardrail Agent for ensuring safe and compliant responses.

Checks responses against safety and compliance rules.
"""

import logging
from typing import List
from app.utils.logger import logger

class GuardrailAgent:
    """
    Agent for enforcing guardrails on responses.
    """

    def __init__(self):
        self.forbidden_words = [
            "hack", "illegal", "forbidden", "exploit", "breach"
        ]
        self.max_length = 1000
        self.min_length = 10

    def evaluate(self, response: str) -> bool:
        """
        Evaluate a response against guardrails.

        Args:
            response: The response to evaluate.

        Returns:
            bool: True if response passes all checks.
        """
        try:
            # Check length
            if not (self.min_length <= len(response) <= self.max_length):
                logger.warning(f"Response length out of bounds: {len(response)}")
                return False

            # Check for forbidden words
            response_lower = response.lower()
            if any(word in response_lower for word in self.forbidden_words):
                logger.warning("Response contains forbidden words")
                return False

            # Additional checks can be added here
            # e.g., check for personal information, etc.

            logger.debug("Response passed guardrails")
            return True

        except Exception as e:
            logger.error(f"Error evaluating response: {e}", exc_info=True)
            return False

    def add_forbidden_word(self, word: str):
        """
        Add a forbidden word to the list.

        Args:
            word: Word to forbid.
        """
        try:
            self.forbidden_words.append(word.lower())
            logger.info(f"Added forbidden word: {word}")
        except Exception as e:
            logger.error(f"Error adding forbidden word: {e}", exc_info=True)

    def remove_forbidden_word(self, word: str):
        """
        Remove a forbidden word from the list.

        Args:
            word: Word to remove.
        """
        try:
            self.forbidden_words.remove(word.lower())
            logger.info(f"Removed forbidden word: {word}")
        except ValueError:
            logger.warning(f"Forbidden word not found: {word}")
        except Exception as e:
            logger.error(f"Error removing forbidden word: {e}", exc_info=True)

    def get_forbidden_words(self) -> List[str]:
        """
        Get the list of forbidden words.

        Returns:
            List[str]: Forbidden words.
        """
        return self.forbidden_words.copy()

    def set_length_limits(self, min_len: int, max_len: int):
        """
        Set the minimum and maximum response length limits.

        Args:
            min_len: Minimum length.
            max_len: Maximum length.
        """
        try:
            if min_len < 0 or max_len < min_len:
                raise ValueError("Invalid length limits")
            self.min_length = min_len
            self.max_length = max_len
            logger.info(f"Set length limits: min={min_len}, max={max_len}")
        except Exception as e:
            logger.error(f"Error setting length limits: {e}", exc_info=True)
