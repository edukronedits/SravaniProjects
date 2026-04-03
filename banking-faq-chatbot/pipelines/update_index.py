"""
Pipeline for updating the vector index.

Handles incremental updates to the FAQ index.
"""

import logging
from typing import List
from app.services.retrieval_service import RetrievalService
from app.pipelines.preprocess import clean_faq_text
from app.utils.logger import logger

def update_vector_store(new_faqs: List[str]) -> int:
    """
    Update the vector store with new FAQ entries.

    Args:
        new_faqs: List of new FAQ texts.

    Returns:
        int: Number of FAQs added.
    """
    try:
        if not new_faqs:
            logger.info("No new FAQs to add")
            return 0

        # Clean the new FAQs
        cleaned_faqs = [clean_faq_text(faq) for faq in new_faqs if faq.strip()]

        if not cleaned_faqs:
            logger.warning("No valid FAQs after cleaning")
            return 0

        # Update the index
        retrieval_service = RetrievalService()
        count = retrieval_service.index_documents(cleaned_faqs)

        logger.info(f"Updated vector store with {count} new FAQs")
        return count

    except Exception as e:
        logger.error(f"Error updating vector store: {e}", exc_info=True)
        raise

def remove_from_index(faq_ids: List[str]) -> int:
    """
    Remove FAQs from the index.

    Args:
        faq_ids: List of FAQ IDs to remove.

    Returns:
        int: Number of FAQs removed.
    """
    try:
        # In a real implementation, this would require index management
        # For now, just log the operation
        logger.info(f"Requested removal of {len(faq_ids)} FAQs")
        # Placeholder - re-index without removed items
        return len(faq_ids)
    except Exception as e:
        logger.error(f"Error removing from index: {e}", exc_info=True)
        raise

def rebuild_index() -> int:
    """
    Completely rebuild the vector index.

    Returns:
        int: Number of documents in the rebuilt index.
    """
    try:
        # This would load all FAQs from source and rebuild
        logger.info("Rebuilding vector index")
        # Placeholder implementation
        retrieval_service = RetrievalService()
        # Assume some documents exist
        documents = ["Sample FAQ document"]  # Load from actual source
        count = retrieval_service.index_documents(documents)
        logger.info(f"Rebuilt index with {count} documents")
        return count
    except Exception as e:
        logger.error(f"Error rebuilding index: {e}", exc_info=True)
        raise

def get_index_stats() -> dict:
    """
    Get statistics about the current index.

    Returns:
        dict: Index statistics.
    """
    try:
        retrieval_service = RetrievalService()
        stats = {
            "total_documents": len(retrieval_service.documents) if retrieval_service.documents else 0,
            "vectorizer_type": type(retrieval_service.vectorizer).__name__ if retrieval_service.vectorizer else None,
            "index_loaded": retrieval_service.vectorizer is not None
        }
        logger.debug(f"Index stats: {stats}")
        return stats
    except Exception as e:
        logger.error(f"Error getting index stats: {e}", exc_info=True)
        return {"error": str(e)}
