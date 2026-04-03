"""
Health check router for the Banking FAQ Chatbot.

Provides endpoints for monitoring the health of the application and its dependencies.
"""

import logging
from fastapi import APIRouter, HTTPException
from app.utils.logger import logger

router = APIRouter()

@router.get("/health")
async def health_check():
    """
    Perform a basic health check.

    Returns:
        dict: Health status information.
    """
    try:
        # In production, check database connections, external services, etc.
        logger.info("Health check performed successfully.")
        return {"status": "healthy", "timestamp": "2023-01-01T00:00:00Z"}
    except Exception as e:
        logger.error(f"Health check failed: {e}")
        raise HTTPException(status_code=503, detail="Service unhealthy")

@router.get("/health/detailed")
async def detailed_health_check():
    """
    Perform a detailed health check including dependencies.

    Returns:
        dict: Detailed health status.
    """
    try:
        # Check LLM service, vector store, etc.
        llm_status = "healthy"  # Placeholder
        vector_store_status = "healthy"  # Placeholder
        logger.info("Detailed health check performed.")
        return {
            "status": "healthy",
            "components": {
                "llm_service": llm_status,
                "vector_store": vector_store_status
            },
            "timestamp": "2023-01-01T00:00:00Z"
        }
    except Exception as e:
        logger.error(f"Detailed health check failed: {e}")
        raise HTTPException(status_code=503, detail="Service unhealthy")

@router.get("/metrics")
async def metrics():
    """
    Expose basic metrics for monitoring.

    Returns:
        dict: Application metrics.
    """
    try:
        # In production, integrate with Prometheus or similar
        return {
            "requests_total": 1000,
            "errors_total": 10,
            "uptime_seconds": 3600
        }
    except Exception as e:
        logger.error(f"Metrics retrieval failed: {e}")
        raise HTTPException(status_code=500, detail="Metrics unavailable")
