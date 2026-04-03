"""
Evaluation API router for Customer Churn Prediction.

Handles model evaluation and performance metrics.
"""

import logging
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional, List
from src.services.evaluation_service import evaluation_service
from src.utils.logger import logger

router = APIRouter()

class EvaluationRequest(BaseModel):
    model_version: Optional[str] = None
    test_dataset: Optional[str] = None
    metrics: Optional[List[str]] = None

class EvaluationResponse(BaseModel):
    model_version: str
    metrics: dict
    evaluation_time: float
    status: str

@router.post("/", response_model=EvaluationResponse)
async def evaluate_model(request: EvaluationRequest):
    """
    Evaluate model performance.

    Args:
        request: Evaluation configuration.

    Returns:
        EvaluationResponse: Evaluation results.
    """
    try:
        logger.info(f"Evaluating model: {request.model_version or 'current'}")

        # Run evaluation
        results = await evaluation_service.evaluate_model(
            model_version=request.model_version,
            test_dataset=request.test_dataset,
            metrics=request.metrics
        )

        logger.info(f"Model evaluation completed: accuracy={results.get('accuracy', 0):.3f}")

        return EvaluationResponse(
            model_version=results.get('model_version', 'unknown'),
            metrics=results.get('metrics', {}),
            evaluation_time=results.get('evaluation_time', 0.0),
            status="completed"
        )

    except Exception as e:
        logger.error(f"Error evaluating model: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail="Failed to evaluate model")

@router.get("/metrics")
async def get_evaluation_metrics():
    """
    Get current model evaluation metrics.

    Returns:
        Dict with evaluation metrics.
    """
    try:
        metrics = await evaluation_service.get_current_metrics()
        return {
            "metrics": metrics,
            "last_evaluated": "2023-01-01T00:00:00Z",
            "model_version": "1.0.0"
        }
    except Exception as e:
        logger.error(f"Error getting metrics: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail="Failed to get metrics")

@router.get("/history")
async def get_evaluation_history(limit: int = 10):
    """
    Get evaluation history.

    Args:
        limit: Maximum number of records to return.

    Returns:
        Dict with evaluation history.
    """
    try:
        history = await evaluation_service.get_evaluation_history(limit)
        return {
            "evaluations": history,
            "total": len(history),
            "limit": limit
        }
    except Exception as e:
        logger.error(f"Error getting evaluation history: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail="Failed to get evaluation history")

@router.post("/compare")
async def compare_models(model_versions: List[str]):
    """
    Compare multiple model versions.

    Args:
        model_versions: List of model versions to compare.

    Returns:
        Dict with comparison results.
    """
    try:
        if not model_versions or len(model_versions) < 2:
            raise HTTPException(status_code=400, detail="At least 2 model versions required for comparison")

        comparison = await evaluation_service.compare_models(model_versions)

        return {
            "comparison": comparison,
            "models_compared": model_versions,
            "best_model": comparison.get("best_model")
        }

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error comparing models: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail="Failed to compare models")

@router.get("/thresholds")
async def get_performance_thresholds():
    """
    Get performance thresholds for model evaluation.

    Returns:
        Dict with performance thresholds.
    """
    return {
        "accuracy_threshold": 0.8,
        "precision_threshold": 0.75,
        "recall_threshold": 0.7,
        "f1_threshold": 0.72,
        "description": "Minimum acceptable performance metrics"
    }

@router.post("/validate")
async def validate_model_performance():
    """
    Validate current model performance against thresholds.

    Returns:
        Dict with validation results.
    """
    try:
        validation = await evaluation_service.validate_performance()

        return {
            "validation": validation,
            "passed": validation.get("all_thresholds_met", False),
            "issues": validation.get("issues", [])
        }

    except Exception as e:
        logger.error(f"Error validating performance: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail="Failed to validate performance")

@router.get("/drift")
async def check_model_drift():
    """
    Check for model drift.

    Returns:
        Dict with drift detection results.
    """
    try:
        drift_results = await evaluation_service.check_drift()

        return {
            "drift_detected": drift_results.get("drift_detected", False),
            "drift_score": drift_results.get("drift_score", 0.0),
            "recommendations": drift_results.get("recommendations", [])
        }

    except Exception as e:
        logger.error(f"Error checking drift: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail="Failed to check model drift")
