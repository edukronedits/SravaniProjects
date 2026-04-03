"""
Query API router for Agentic Business Intelligence System.

Handles natural language queries and converts them to actionable insights.
"""

import logging
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional, List
from app.agents.orchestrator import orchestrator
from app.models.query_model import QueryRequest, QueryResponse
from app.utils.logger import logger

router = APIRouter()

@router.post("/", response_model=QueryResponse)
async def process_query(request: QueryRequest):
    """
    Process a natural language business query.

    Args:
        request: Query request with natural language text.

    Returns:
        QueryResponse: Processed query results.
    """
    try:
        if not request.query or not request.query.strip():
            raise HTTPException(status_code=400, detail="Query text is required")

        logger.info(f"Processing query: {request.query[:100]}...")

        # Process query through orchestrator
        result = await orchestrator.process_query(request.query, request.context)

        logger.info(f"Query processed successfully, result type: {result.get('type', 'unknown')}")

        return QueryResponse(
            query=request.query,
            result=result,
            confidence_score=result.get('confidence', 0.8),
            processing_time=result.get('processing_time', 0.0)
        )

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error processing query: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail="Failed to process query")

@router.post("/batch")
async def process_batch_queries(requests: List[QueryRequest]):
    """
    Process multiple queries in batch.

    Args:
        requests: List of query requests.

    Returns:
        Dict with batch results.
    """
    try:
        if not requests:
            raise HTTPException(status_code=400, detail="At least one query is required")

        if len(requests) > 10:
            raise HTTPException(status_code=400, detail="Maximum 10 queries per batch")

        results = []
        for i, req in enumerate(requests):
            try:
                result = await orchestrator.process_query(req.query, req.context)
                results.append({
                    "index": i,
                    "query": req.query,
                    "result": result,
                    "status": "success"
                })
            except Exception as e:
                logger.error(f"Error processing query {i}: {e}", exc_info=True)
                results.append({
                    "index": i,
                    "query": req.query,
                    "error": str(e),
                    "status": "error"
                })

        logger.info(f"Batch processing completed: {len(results)} queries")

        return {
            "results": results,
            "total_processed": len([r for r in results if r["status"] == "success"]),
            "total_failed": len([r for r in results if r["status"] == "error"])
        }

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error in batch processing: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail="Failed to process batch")

@router.get("/history")
async def get_query_history(limit: int = 50, offset: int = 0):
    """
    Get query processing history.

    Args:
        limit: Maximum number of records to return.
        offset: Number of records to skip.

    Returns:
        Dict with query history.
    """
    try:
        # In production, fetch from database
        return {
            "queries": [],
            "total": 0,
            "limit": limit,
            "offset": offset
        }
    except Exception as e:
        logger.error(f"Error getting query history: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail="Failed to get query history")

@router.get("/types")
async def get_supported_query_types():
    """
    Get list of supported query types.

    Returns:
        Dict with supported query types.
    """
    return {
        "types": [
            "data_analysis",
            "trend_analysis",
            "comparison",
            "forecasting",
            "anomaly_detection",
            "correlation_analysis"
        ],
        "description": "Supported business intelligence query types"
    }
