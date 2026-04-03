"""
Training API router for Customer Churn Prediction.

Handles model training and retraining requests.
"""

import logging
from fastapi import APIRouter, HTTPException, BackgroundTasks
from pydantic import BaseModel
from typing import Optional, Dict, Any
from src.services.training_service import training_service
from src.utils.logger import logger

router = APIRouter()

class TrainingRequest(BaseModel):
    dataset_path: str
    target_column: str = "churn"
    test_size: float = 0.2
    random_state: int = 42
    hyperparameters: Optional[Dict[str, Any]] = None

class TrainingResponse(BaseModel):
    training_id: str
    status: str
    message: str
    estimated_time: float

@router.post("/", response_model=TrainingResponse)
async def train_model(request: TrainingRequest, background_tasks: BackgroundTasks):
    """
    Train a new churn prediction model.

    Args:
        request: Training configuration.
        background_tasks: FastAPI background tasks.

    Returns:
        TrainingResponse: Training initiation response.
    """
    try:
        logger.info(f"Starting model training with dataset: {request.dataset_path}")

        # Validate training request
        if not await training_service.validate_dataset(request.dataset_path):
            raise HTTPException(status_code=400, detail="Invalid dataset")

        # Start training in background
        training_id = await training_service.start_training(request)

        background_tasks.add_task(training_service.run_training, training_id)

        return TrainingResponse(
            training_id=training_id,
            status="started",
            message="Model training initiated",
            estimated_time=300.0  # 5 minutes
        )

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error starting training: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail="Failed to start training")

@router.get("/status/{training_id}")
async def get_training_status(training_id: str):
    """
    Get status of a training job.

    Args:
        training_id: Training job identifier.

    Returns:
        Dict with training status.
    """
    try:
        status = await training_service.get_training_status(training_id)

        if not status:
            raise HTTPException(status_code=404, detail="Training job not found")

        return status

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error getting training status: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail="Failed to get training status")

@router.post("/retrain")
async def retrain_model(background_tasks: BackgroundTasks):
    """
    Retrain the current model with new data.

    Args:
        background_tasks: FastAPI background tasks.

    Returns:
        Dict with retraining information.
    """
    try:
        logger.info("Starting model retraining")

        # Start retraining
        training_id = await training_service.start_retraining()

        background_tasks.add_task(training_service.run_retraining, training_id)

        return {
            "training_id": training_id,
            "status": "started",
            "message": "Model retraining initiated",
            "type": "retraining"
        }

    except Exception as e:
        logger.error(f"Error starting retraining: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail="Failed to start retraining")

@router.get("/history")
async def get_training_history(limit: int = 10):
    """
    Get training history.

    Args:
        limit: Maximum number of records to return.

    Returns:
        Dict with training history.
    """
    try:
        history = await training_service.get_training_history(limit)
        return {
            "trainings": history,
            "total": len(history),
            "limit": limit
        }
    except Exception as e:
        logger.error(f"Error getting training history: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail="Failed to get training history")

@router.post("/validate/{training_id}")
async def validate_training(training_id: str):
    """
    Validate a trained model.

    Args:
        training_id: Training job identifier.

    Returns:
        Dict with validation results.
    """
    try:
        validation_results = await training_service.validate_model(training_id)

        return {
            "training_id": training_id,
            "validation_results": validation_results,
            "passed": validation_results.get("accuracy", 0) > 0.7
        }

    except Exception as e:
        logger.error(f"Error validating training: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail="Failed to validate training")

@router.post("/deploy/{training_id}")
async def deploy_model(training_id: str):
    """
    Deploy a trained model.

    Args:
        training_id: Training job identifier.

    Returns:
        Dict with deployment information.
    """
    try:
        deployment_info = await training_service.deploy_model(training_id)

        return {
            "training_id": training_id,
            "deployment": deployment_info,
            "status": "deployed"
        }

    except Exception as e:
        logger.error(f"Error deploying model: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail="Failed to deploy model")
