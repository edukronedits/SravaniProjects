"""
Ingestion pipeline for medical reports.

Handles loading and initial processing of medical report data.
"""

import os
import logging
from typing import str, List, Optional
from app.utils.logger import logger
from app.utils.config import settings

def ingest_file(file_path: str) -> str:
    """
    Ingest a single file and return its content.

    Args:
        file_path: Path to the file to ingest.

    Returns:
        str: Content of the file.
    """
    try:
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")

        file_size = os.path.getsize(file_path)
        if file_size > settings.max_text_length * 10:  # Rough estimate
            logger.warning(f"File {file_path} is very large ({file_size} bytes)")

        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()

        logger.info(f"File ingested: {file_path}, size: {len(content)} characters")
        return content

    except Exception as e:
        logger.error(f"Error ingesting file {file_path}: {e}", exc_info=True)
        return ""

def ingest_directory(directory_path: str, file_extensions: Optional[List[str]] = None) -> List[dict]:
    """
    Ingest all files from a directory.

    Args:
        directory_path: Path to the directory.
        file_extensions: List of file extensions to include (optional).

    Returns:
        List[dict]: List of file contents with metadata.
    """
    try:
        if not os.path.exists(directory_path):
            raise FileNotFoundError(f"Directory not found: {directory_path}")

        if file_extensions is None:
            file_extensions = settings.supported_file_types

        files_data = []

        for filename in os.listdir(directory_path):
            file_path = os.path.join(directory_path, filename)

            if not os.path.isfile(file_path):
                continue

            # Check extension
            from pathlib import Path
            suffix = Path(filename).suffix.lower()
            if suffix not in file_extensions:
                continue

            content = ingest_file(file_path)
            if content:
                files_data.append({
                    "filename": filename,
                    "path": file_path,
                    "content": content,
                    "size": len(content)
                })

        logger.info(f"Directory ingested: {directory_path}, {len(files_data)} files processed")
        return files_data

    except Exception as e:
        logger.error(f"Error ingesting directory {directory_path}: {e}", exc_info=True)
        return []

def validate_file_content(content: str) -> bool:
    """
    Validate that file content is suitable for processing.

    Args:
        content: File content to validate.

    Returns:
        bool: True if content is valid.
    """
    try:
        if not content or not content.strip():
            return False

        # Check minimum length
        if len(content) < 50:
            return False

        # Check for too many non-text characters
        text_chars = sum(1 for c in content if c.isalpha() or c.isspace())
        if text_chars / len(content) < 0.5:
            return False

        return True

    except Exception as e:
        logger.error(f"Error validating file content: {e}", exc_info=True)
        return False

def get_file_metadata(file_path: str) -> dict:
    """
    Get metadata about a file.

    Args:
        file_path: Path to the file.

    Returns:
        dict: File metadata.
    """
    try:
        stat = os.stat(file_path)
        return {
            "path": file_path,
            "size": stat.st_size,
            "modified": stat.st_mtime,
            "created": stat.st_ctime,
            "extension": os.path.splitext(file_path)[1]
        }
    except Exception as e:
        logger.error(f"Error getting file metadata for {file_path}: {e}", exc_info=True)
        return {}

def batch_ingest(files: List[str]) -> List[dict]:
    """
    Ingest multiple files in batch.

    Args:
        files: List of file paths.

    Returns:
        List[dict]: List of file data.
    """
    try:
        batch_data = []
        for file_path in files:
            content = ingest_file(file_path)
            if content and validate_file_content(content):
                metadata = get_file_metadata(file_path)
                batch_data.append({
                    **metadata,
                    "content": content
                })

        logger.info(f"Batch ingestion completed: {len(batch_data)} valid files")
        return batch_data

    except Exception as e:
        logger.error(f"Error in batch ingestion: {e}", exc_info=True)
        return []
