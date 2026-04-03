"""
OCR Service for extracting text from images and PDFs.

This service handles optical character recognition for medical documents.
"""

import logging
import io
from typing import Optional
from PIL import Image
import pytesseract
from app.utils.logger import logger

class OCRService:
    """
    Service for extracting text from images and PDF documents.
    """

    def __init__(self):
        self.supported_formats = ['jpeg', 'jpg', 'png', 'pdf']
        self.max_image_size = (3000, 3000)  # Max dimensions
        self.confidence_threshold = 60  # Minimum OCR confidence

    def extract_text(self, file_bytes: bytes) -> str:
        """
        Extract text from file bytes.

        Args:
            file_bytes: The file content as bytes.

        Returns:
            str: Extracted text.
        """
        try:
            # Determine file type
            if self._is_pdf(file_bytes):
                text = self._extract_from_pdf(file_bytes)
            else:
                text = self._extract_from_image(file_bytes)

            # Clean and validate extracted text
            cleaned_text = self._clean_extracted_text(text)

            logger.info(f"Text extracted successfully, length: {len(cleaned_text)}")
            return cleaned_text

        except Exception as e:
            logger.error(f"Error extracting text: {e}", exc_info=True)
            return ""

    def _is_pdf(self, file_bytes: bytes) -> bool:
        """Check if the file is a PDF."""
        return file_bytes.startswith(b'%PDF-')

    def _extract_from_image(self, image_bytes: bytes) -> str:
        """
        Extract text from image bytes.

        Args:
            image_bytes: Image file bytes.

        Returns:
            str: Extracted text.
        """
        try:
            # Open image
            image = Image.open(io.BytesIO(image_bytes))

            # Resize if too large
            if image.size[0] > self.max_image_size[0] or image.size[1] > self.max_image_size[1]:
                image.thumbnail(self.max_image_size, Image.LANCZOS)

            # Convert to RGB if necessary
            if image.mode not in ('L', 'RGB'):
                image = image.convert('RGB')

            # Extract text
            text = pytesseract.image_to_string(image, lang='eng')

            return text

        except Exception as e:
            logger.error(f"Error extracting from image: {e}", exc_info=True)
            return ""

    def _extract_from_pdf(self, pdf_bytes: bytes) -> str:
        """
        Extract text from PDF bytes.

        Args:
            pdf_bytes: PDF file bytes.

        Returns:
            str: Extracted text.
        """
        try:
            # For PDF extraction, we'd use a library like PyPDF2 or pdfplumber
            # Placeholder implementation
            logger.warning("PDF extraction not fully implemented")
            return "PDF text extraction placeholder"

        except Exception as e:
            logger.error(f"Error extracting from PDF: {e}", exc_info=True)
            return ""

    def _clean_extracted_text(self, text: str) -> str:
        """
        Clean and normalize extracted text.

        Args:
            text: Raw extracted text.

        Returns:
            str: Cleaned text.
        """
        if not text:
            return ""

        # Remove excessive whitespace
        import re
        text = re.sub(r'\s+', ' ', text)
        text = text.strip()

        # Remove non-printable characters
        text = ''.join(c for c in text if c.isprintable())

        return text

    def get_supported_formats(self) -> list:
        """
        Get list of supported file formats.

        Returns:
            list: Supported formats.
        """
        return self.supported_formats.copy()

    def validate_image_quality(self, image_bytes: bytes) -> dict:
        """
        Validate image quality for OCR.

        Args:
            image_bytes: Image bytes.

        Returns:
            dict: Quality metrics.
        """
        try:
            image = Image.open(io.BytesIO(image_bytes))
            width, height = image.size

            # Basic quality checks
            quality_score = min(width * height / (1000 * 1000), 1.0)  # Normalize to 0-1

            return {
                "width": width,
                "height": height,
                "quality_score": quality_score,
                "is_suitable": quality_score > 0.1
            }

        except Exception as e:
            logger.error(f"Error validating image quality: {e}", exc_info=True)
            return {"error": str(e)}
