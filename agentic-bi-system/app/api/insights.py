"""
Insights API router for Agentic Business Intelligence System.

Handles generation and retrieval of business insights.
"""

import logging
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional, List
from app.agents.orchestrator import orchestrator
from app.models.insight_model import InsightRequest, InsightResponse
from app.utils.logger import logger

router = APIRouter()

@router.post("/", response_model=InsightResponse)
async def generate_insights(request: InsightRequest):
    """
    Generate business insights from data.

    Args:
        request: Insight generation request.

    Returns:
        InsightResponse: Generated insights.
    """
    try:
        if not request.data_source and not request.query:
            raise HTTPException(status_code=400, detail="Either data_source or query must be provided")

        logger.info(f"Generating insights for data source: {request.data_source}")

        # Generate insights through orchestrator
        insights = await orchestrator.generate_insights(
            data_source=request.data_source,
            query=request.query,
            insight_type=request.insight_type
        )

        logger.info(f"Insights generated: {len(insights.get('insights', []))} items")

        return InsightResponse(
            insights=insights.get('insights', []),
            data_source=request.data_source,
            insight_type=request.insight_type,
            confidence_score=insights.get('confidence', 0.8),
            generated_at=insights.get('timestamp')
        )

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error generating insights: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail="Failed to generate insights")

@router.get("/{insight_id}")
async def get_insight(insight_id: str):
    """
    Get a specific insight by ID.

    Args:
        insight_id: Unique identifier for the insight.

    Returns:
        Dict with insight details.
    """
    try:
        # In production, fetch from database
        return {
            "insight_id": insight_id,
            "error": "Insight not found"
        }
    except Exception as e:
        logger.error(f"Error getting insight {insight_id}: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail="Failed to get insight")

@router.get("/")
async def list_insights(
    data_source: Optional[str] = None,
    insight_type: Optional[str] = None,
    limit: int = 20
):
    """
    List available insights with optional filtering.

    Args:
        data_source: Filter by data source.
        insight_type: Filter by insight type.
        limit: Maximum number of insights to return.

    Returns:
        Dict with insights list.
    """
    try:
        # In production, query database with filters
        return {
            "insights": [],
            "total": 0,
            "filters": {
                "data_source": data_source,
                "insight_type": insight_type
            },
            "limit": limit
        }
    except Exception as e:
        logger.error(f"Error listing insights: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail="Failed to list insights")

@router.post("/validate")
async def validate_insights(insights: List[dict]):
    """
    Validate the quality of generated insights.

    Args:
        insights: List of insights to validate.

    Returns:
        Dict with validation results.
    """
    try:
        if not insights:
            raise HTTPException(status_code=400, detail="At least one insight is required")

        validation_results = []
        for i, insight in enumerate(insights):
            # Basic validation
            is_valid = self._validate_insight(insight)
            validation_results.append({
                "index": i,
                "is_valid": is_valid,
                "score": 0.9 if is_valid else 0.3
            })

        return {
            "validations": validation_results,
            "overall_score": sum(r["score"] for r in validation_results) / len(validation_results)
        }

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error validating insights: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail="Failed to validate insights")

def _validate_insight(self, insight: dict) -> bool:
    """Validate a single insight."""
    try:
        required_fields = ["title", "description", "confidence"]
        return all(field in insight for field in required_fields)
    except Exception:
        return False
