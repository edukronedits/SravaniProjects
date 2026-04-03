"""
Validation API router for Medical Report Summarization.

Handles validation of summaries and reports.
"""

import logging
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional
from app.services.evaluation_service import validate_summary
from app.utils.logger import logger

router = APIRouter()

class ValidationRequest(BaseModel):
    text: str
    summary: str
    expected_score: Optional[float] = None

class ValidationResponse(BaseModel):
    score: float
    is_valid: bool
    feedback: str

@router.post("/", response_model=ValidationResponse)
async def validate(request: ValidationRequest):
    """
    Validate a summary against the original text.

    Args:
        request: Validation request with text and summary.

    Returns:
        ValidationResponse: Validation results.
    """
    try:
        if not request.text or not request.summary:
            raise HTTPException(status_code=400, detail="Both text and summary are required")

        score = validate_summary(request.text, request.summary)

        # Determine if valid based on threshold
        threshold = 0.6
        is_valid = score >= threshold

        # Generate feedback
        if is_valid:
            feedback = f"Good summary with score {score:.2f}"
        else:
            feedback = f"Summary needs improvement. Score: {score:.2f}"

        logger.info(f"Validation completed, score: {score:.2f}, valid: {is_valid}")

        return ValidationResponse(
            score=score,
            is_valid=is_valid,
            feedback=feedback
        )

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error validating summary: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail="Failed to validate summary")

@router.post("/batch")
async def validate_batch(requests: list[ValidationRequest]):
    """
    Validate multiple summaries.

    Args:
        requests: List of validation requests.

    Returns:
        Dict with batch validation results.
    """
    try:
        if not requests:
            raise HTTPException(status_code=400, detail="At least one validation request required")

        if len(requests) > 10:
            raise HTTPException(status_code=400, detail="Maximum 10 validations per batch")

        results = []
        for i, req in enumerate(requests):
            if not req.text or not req.summary:
                results.append({
                    "index": i,
                    "error": "Missing text or summary"
                })
                continue

            score = validate_summary(req.text, req.summary)
            is_valid = score >= 0.6

            results.append({
                "index": i,
                "score": score,
                "is_valid": is_valid,
                "feedback": "Good" if is_valid else "Needs improvement"
            })

        logger.info(f"Batch validation completed for {len(results)} items")

        return {
            "validations": results,
            "total_processed": len([r for r in results if "error" not in r])
        }

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error in batch validation: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail="Failed to validate batch")

@router.get("/metrics")
async def get_validation_metrics():
    """
    Get validation metrics and statistics.

    Returns:
        Dict with validation metrics.
    """
    try:
        # In production, track actual metrics
        return {
            "total_validations": 500,
            "average_score": 0.75,
            "validation_threshold": 0.6,
            "pass_rate": 0.82
        }
    except Exception as e:
        logger.error(f"Error getting validation metrics: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail="Failed to retrieve metrics")

@router.get("/threshold")
async def get_validation_threshold():
    """
    Get the current validation threshold.

    Returns:
        Dict with threshold information.
    """
    return {
        "threshold": 0.6,
        "description": "Minimum score required for a summary to be considered valid"
    }
