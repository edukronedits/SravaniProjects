"""
Embedding pipeline for creating vector representations.

Generates embeddings for FAQ data and builds the vector index.
"""

import os
import logging
import csv
from typing import List
from app.services.retrieval_service import RetrievalService
from app.pipelines.preprocess import clean_faq_text, split_faq_into_qa_pairs
from app.utils.logger import logger
from app.utils.config import settings

def build_index_from_csv(csv_path: str = 'data/raw/faqs.csv') -> int:
    """
    Build the vector index from a CSV file.

    Args:
        csv_path: Path to the CSV file.

    Returns:
        int: Number of documents indexed.
    """
    try:
        if not os.path.exists(csv_path):
            logger.error(f"CSV file not found: {csv_path}")
            raise FileNotFoundError(csv_path)

        documents = []
        with open(csv_path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                question = clean_faq_text(row.get('question', ''))
                answer = clean_faq_text(row.get('answer', ''))
                if question and answer:
                    doc = f"Question: {question} Answer: {answer}"
                    documents.append(doc)

        if not documents:
            logger.warning("No valid documents found in CSV")
            return 0

        retrieval_service = RetrievalService()
        count = retrieval_service.index_documents(documents)

        logger.info(f"Indexed {count} documents from {csv_path}")
        return count

    except Exception as e:
        logger.error(f"Error building index from CSV: {e}", exc_info=True)
        raise

def build_index_from_text_files(directory: str = 'data/raw') -> int:
    """
    Build the vector index from text files in a directory.

    Args:
        directory: Directory containing text files.

    Returns:
        int: Number of documents indexed.
    """
    try:
        if not os.path.exists(directory):
            logger.error(f"Directory not found: {directory}")
            raise FileNotFoundError(directory)

        documents = []
        for filename in os.listdir(directory):
            if filename.endswith('.txt'):
                filepath = os.path.join(directory, filename)
                with open(filepath, 'r', encoding='utf-8') as f:
                    content = f.read()
                    cleaned = clean_faq_text(content)
                    if cleaned:
                        documents.append(cleaned)

        if not documents:
            logger.warning("No valid documents found in directory")
            return 0

        retrieval_service = RetrievalService()
        count = retrieval_service.index_documents(documents)

        logger.info(f"Indexed {count} documents from {directory}")
        return count

    except Exception as e:
        logger.error(f"Error building index from text files: {e}", exc_info=True)
        raise

def update_index_with_new_documents(new_documents: List[str]) -> int:
    """
    Update the existing index with new documents.

    Args:
        new_documents: List of new documents to add.

    Returns:
        int: Number of new documents added.
    """
    try:
        if not new_documents:
            logger.info("No new documents to add")
            return 0

        retrieval_service = RetrievalService()

        # Load existing documents
        existing_docs = []  # In production, load from index metadata

        # Combine and re-index
        all_docs = existing_docs + new_documents
        count = retrieval_service.index_documents(all_docs)

        logger.info(f"Updated index with {len(new_documents)} new documents")
        return len(new_documents)

    except Exception as e:
        logger.error(f"Error updating index: {e}", exc_info=True)
        raise

def validate_index() -> bool:
    """
    Validate that the vector index is properly built.

    Returns:
        bool: True if index is valid.
    """
    try:
        retrieval_service = RetrievalService()
        # Simple validation - check if index exists
        return retrieval_service.vectorizer is not None
    except Exception as e:
        logger.error(f"Error validating index: {e}", exc_info=True)
        return False
