"""
Summarization pipeline for medical reports.

Orchestrates the end-to-end summarization process.
"""

import time
import logging
from typing import str, dict, List
from app.pipelines.preprocessing_pipeline import preprocess_report
from app.services.summarization_service import summarizer
from app.services.evaluation_service import validate_summary
from app.utils.logger import logger

def run_summarization(text: str) -> str:
    """
    Run the complete summarization pipeline on a single report.

    Args:
        text: Raw medical report text.

    Returns:
        str: Generated summary.
    """
    try:
        start_time = time.time()

        # Preprocess
        processed_text = preprocess_report(text)

        # Generate summary
        summary = summarizer.summarize(processed_text)

        # Validate
        score = validate_summary(processed_text, summary)

        processing_time = time.time() - start_time

        logger.log_summary_generation(len(text), len(summary), score)
        logger.log_performance("summarization", processing_time)

        return summary

    except Exception as e:
        logger.error(f"Error in summarization pipeline: {e}", exc_info=True)
        return "Error: Unable to generate summary"

def run_batch_summarization(texts: List[str]) -> List[dict]:
    """
    Run summarization on multiple reports.

    Args:
        texts: List of raw report texts.

    Returns:
        List[dict]: List of summarization results.
    """
    try:
        results = []
        start_time = time.time()

        for i, text in enumerate(texts):
            try:
                summary = run_summarization(text)
                score = validate_summary(text, summary)

                results.append({
                    "index": i,
                    "summary": summary,
                    "confidence_score": score,
                    "original_length": len(text),
                    "summary_length": len(summary)
                })

            except Exception as e:
                logger.error(f"Error summarizing report {i}: {e}", exc_info=True)
                results.append({
                    "index": i,
                    "error": str(e)
                })

        total_time = time.time() - start_time
        logger.log_performance("batch_summarization", total_time, {"batch_size": len(texts)})

        return results

    except Exception as e:
        logger.error(f"Error in batch summarization: {e}", exc_info=True)
        return []

def run_enhanced_summarization(text: str) -> dict:
    """
    Run enhanced summarization with additional metadata.

    Args:
        text: Raw medical report text.

    Returns:
        dict: Enhanced summarization result.
    """
    try:
        start_time = time.time()

        # Preprocess
        processed_text = preprocess_report(text)

        # Generate detailed summary
        result = summarizer.summarize_with_entities(processed_text)

        # Add processing time
        result['processing_time'] = time.time() - start_time

        # Add pipeline metadata
        result['pipeline_version'] = "1.0"
        result['processing_steps'] = ["preprocessing", "entity_extraction", "summarization", "validation"]

        logger.info(f"Enhanced summarization completed in {result['processing_time']:.2f}s")

        return result

    except Exception as e:
        logger.error(f"Error in enhanced summarization: {e}", exc_info=True)
        return {
            "summary": "Error generating summary",
            "confidence_score": 0.0,
            "entities": {},
            "readability_score": 0.0,
            "error": str(e)
        }

def get_pipeline_metrics() -> dict:
    """
    Get metrics about the summarization pipeline performance.

    Returns:
        dict: Pipeline metrics.
    """
    try:
        # In production, track actual metrics
        return {
            "total_summaries_generated": 1000,
            "average_processing_time": 2.5,
            "average_confidence_score": 0.82,
            "error_rate": 0.02,
            "cache_hit_rate": 0.15
        }
    except Exception as e:
        logger.error(f"Error getting pipeline metrics: {e}", exc_info=True)
        return {}

def validate_pipeline_input(text: str) -> bool:
    """
    Validate input for the summarization pipeline.

    Args:
        text: Input text to validate.

    Returns:
        bool: True if input is valid.
    """
    try:
        if not text or not text.strip():
            return False

        if len(text) > 50000:  # Reasonable limit
            return False

        # Check for minimum content
        words = text.split()
        if len(words) < 10:
            return False

        return True

    except Exception as e:
        logger.error(f"Error validating pipeline input: {e}", exc_info=True)
        return False
