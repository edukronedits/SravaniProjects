"""
Summarization API router for Medical Report Summarization.

Handles requests for summarizing medical reports.
"""

import logging
from fastapi import APIRouter, HTTPException
from app.models.report_model import ReportInput
from app.models.summary_model import SummaryOutput
from app.services.summarization_service import summarizer
from app.services.evaluation_service import validate_summary
from app.utils.logger import logger

router = APIRouter()

@router.post("/", response_model=SummaryOutput)
async def create_summary(payload: ReportInput):
    """
    Create a summary of a medical report.

    Args:
        payload: The report input containing the text.

    Returns:
        SummaryOutput: The generated summary.
    """
    try:
        if not payload.text or not payload.text.strip():
            raise HTTPException(status_code=400, detail="Report text is required and cannot be empty")

        logger.info(f"Processing report summarization request, text length: {len(payload.text)}")

        # Generate summary
        summary = summarizer.summarize(payload.text)

        # Validate summary
        score = validate_summary(payload.text, summary)

        logger.info(f"Summary generated successfully, score: {score:.2f}")

        return SummaryOutput(
            summary=summary,
            confidence_score=score,
            original_length=len(payload.text),
            summary_length=len(summary)
        )

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error creating summary: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail="Failed to generate summary")

@router.post("/batch")
async def create_batch_summaries(payloads: list[ReportInput]):
    """
    Create summaries for multiple medical reports.

    Args:
        payloads: List of report inputs.

    Returns:
        List of summaries.
    """
    try:
        if not payloads:
            raise HTTPException(status_code=400, detail="At least one report is required")

        if len(payloads) > 10:
            raise HTTPException(status_code=400, detail="Maximum 10 reports per batch")

        summaries = []
        for i, payload in enumerate(payloads):
            if not payload.text or not payload.text.strip():
                logger.warning(f"Skipping empty report at index {i}")
                continue

            summary = summarizer.summarize(payload.text)
            score = validate_summary(payload.text, summary)

            summaries.append({
                "summary": summary,
                "confidence_score": score,
                "index": i
            })

        logger.info(f"Processed batch of {len(summaries)} summaries")
        return {"summaries": summaries, "total_processed": len(summaries)}

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error processing batch summaries: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail="Failed to process batch")

@router.get("/stats")
async def get_summarization_stats():
    """
    Get statistics about summarization operations.

    Returns:
        Dict with statistics.
    """
    try:
        # In production, track actual metrics
        return {
            "total_summaries_generated": 1000,
            "average_confidence_score": 0.85,
            "average_processing_time": 2.5
        }
    except Exception as e:
        logger.error(f"Error getting stats: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail="Failed to retrieve stats")
