"""
Prompt Service for managing and formatting prompts.

Handles the creation and formatting of prompts for the LLM.
"""

import logging
from typing import Dict, Any
from app.utils.logger import logger

class PromptService:
    """
    Service for managing LLM prompts and templates.
    """

    def __init__(self):
        self.templates = {
            "faq": "Context: {context}
Question: {question}
Provide a concise, accurate answer based on the context.",
            "compliance": "Ensure the response is compliant with banking regulations and does not provide financial advice.",
            "system": "You are a helpful banking assistant. Always be polite and informative."
        }

    def format_faq_prompt(self, question: str, context: str) -> str:
        """
        Format a FAQ prompt with question and context.

        Args:
            question: The user's question.
            context: Retrieved context.

        Returns:
            str: Formatted prompt.
        """
        try:
            template = self.templates["faq"]
            prompt = template.format(question=question, context=context)
            logger.debug("Formatted FAQ prompt")
            return prompt
        except KeyError as e:
            logger.error(f"Template not found: {e}")
            return f"Question: {question}
Context: {context}"
        except Exception as e:
            logger.error(f"Error formatting prompt: {e}", exc_info=True)
            return f"Question: {question}
Context: {context}"

    def format_system_prompt(self) -> str:
        """
        Get the system prompt.

        Returns:
            str: System prompt.
        """
        return self.templates["system"]

    def format_compliance_prompt(self) -> str:
        """
        Get the compliance prompt.

        Returns:
            str: Compliance prompt.
        """
        return self.templates["compliance"]

    def add_template(self, name: str, template: str):
        """
        Add a new prompt template.

        Args:
            name: Template name.
            template: Template string.
        """
        try:
            self.templates[name] = template
            logger.info(f"Added template: {name}")
        except Exception as e:
            logger.error(f"Error adding template: {e}", exc_info=True)

    def get_template(self, name: str) -> str:
        """
        Get a prompt template by name.

        Args:
            name: Template name.

        Returns:
            str: Template string.
        """
        try:
            return self.templates[name]
        except KeyError:
            logger.warning(f"Template not found: {name}")
            return ""

    def list_templates(self) -> Dict[str, str]:
        """
        List all available templates.

        Returns:
            Dict[str, str]: Dictionary of templates.
        """
        return self.templates.copy()

    def validate_template(self, template: str) -> bool:
        """
        Validate a template string.

        Args:
            template: Template to validate.

        Returns:
            bool: True if valid.
        """
        # Basic validation - check for required placeholders
        required = ["{question}", "{context}"]
        return all(placeholder in template for placeholder in required)
