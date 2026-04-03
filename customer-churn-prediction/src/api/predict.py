"""
Prediction API router for Customer Churn Prediction.

Handles customer churn prediction requests.
"""

import logging
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional, List
from src.models.customer_model import CustomerData
from src.models.prediction_model import PredictionResponse, BatchPredictionResponse
from src.services.prediction_service import prediction_service
from src.utils.logger import logger

router = APIRouter()

@router.post("/", response_model=PredictionResponse)
async def predict_churn(customer: CustomerData):
    """
    Predict churn probability for a single customer.

    Args:
        customer: Customer data for prediction.

    Returns:
        PredictionResponse: Churn prediction results.
    """
    try:
        logger.info(f"Predicting churn for customer: {customer.customer_id}")

        # Make prediction
        prediction = await prediction_service.predict_single(customer)

        logger.info(f"Churn prediction completed: {prediction.churn_probability:.3f}")

        return prediction

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error predicting churn: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail="Failed to predict churn")

@router.post("/batch")
async def predict_batch(customers: List[CustomerData]):
    """
    Predict churn for multiple customers.

    Args:
        customers: List of customer data.

    Returns:
        BatchPredictionResponse: Batch prediction results.
    """
    try:
        if not customers:
            raise HTTPException(status_code=400, detail="At least one customer is required")

        if len(customers) > 100:
            raise HTTPException(status_code=400, detail="Maximum 100 customers per batch")

        logger.info(f"Predicting churn for batch of {len(customers)} customers")

        # Make batch predictions
        predictions = await prediction_service.predict_batch(customers)

        logger.info(f"Batch prediction completed for {len(predictions)} customers")

        return BatchPredictionResponse(
            predictions=predictions,
            total_customers=len(predictions),
            average_churn_probability=sum(p.churn_probability for p in predictions) / len(predictions)
        )

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error in batch prediction: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail="Failed to predict batch")

@router.get("/features")
async def get_required_features():
    """
    Get list of required features for prediction.

    Returns:
        Dict with feature information.
    """
    try:
        features = prediction_service.get_required_features()
        return {
            "features": features,
            "total_features": len(features),
            "description": "Features required for churn prediction"
        }
    except Exception as e:
        logger.error(f"Error getting features: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail="Failed to get features")

@router.post("/explain/{customer_id}")
async def explain_prediction(customer_id: str, customer: CustomerData):
    """
    Explain churn prediction for a customer.

    Args:
        customer_id: Customer identifier.
        customer: Customer data.

    Returns:
        Dict with prediction explanation.
    """
    try:
        explanation = await prediction_service.explain_prediction(customer)

        return {
            "customer_id": customer_id,
            "explanation": explanation,
            "feature_importance": explanation.get("feature_importance", {}),
            "key_factors": explanation.get("key_factors", [])
        }

    except Exception as e:
        logger.error(f"Error explaining prediction: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail="Failed to explain prediction")

@router.get("/stats")
async def get_prediction_stats():
    """
    Get prediction statistics.

    Returns:
        Dict with prediction metrics.
    """
    try:
        # In production, track actual metrics
        return {
            "total_predictions": 10000,
            "average_churn_probability": 0.23,
            "predictions_today": 150,
            "model_accuracy": 0.85
        }
    except Exception as e:
        logger.error(f"Error getting prediction stats: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail="Failed to get stats")
