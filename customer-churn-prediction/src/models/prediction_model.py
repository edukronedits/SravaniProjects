"""
Models for prediction results in Customer Churn Prediction.

Pydantic models for prediction outputs and evaluation.
"""

from pydantic import BaseModel, Field
from typing import Optional, Dict, Any, List
from datetime import datetime

class PredictionResult(BaseModel):
    """
    Model for individual churn prediction results.
    """
    customer_id: str = Field(..., description="Customer identifier")
    churn_probability: float = Field(..., ge=0.0, le=1.0, description="Probability of churn")
    churn_prediction: bool = Field(..., description="Binary churn prediction")
    confidence_score: float = Field(..., ge=0.0, le=1.0, description="Prediction confidence score")
    feature_contributions: Optional[Dict[str, float]] = Field(None, description="Feature contribution scores")
    prediction_timestamp: datetime = Field(default_factory=datetime.utcnow, description="Prediction timestamp")
    model_version: Optional[str] = Field(None, description="Model version used")

    class Config:
        schema_extra = {
            "example": {
                "customer_id": "CUST_001",
                "churn_probability": 0.23,
                "churn_prediction": False,
                "confidence_score": 0.54,
                "feature_contributions": {
                    "tenure": -0.15,
                    "monthly_charges": 0.08,
                    "contract_type": -0.12
                },
                "prediction_timestamp": "2023-01-01T10:00:00Z",
                "model_version": "1.0.0"
            }
        }

class BatchPredictionResponse(BaseModel):
    """
    Model for batch prediction responses.
    """
    predictions: List[PredictionResult] = Field(..., description="List of prediction results")
    total_customers: int = Field(..., ge=0, description="Total number of customers processed")
    average_churn_probability: float = Field(..., ge=0.0, le=1.0, description="Average churn probability")
    high_risk_customers: int = Field(..., ge=0, description="Number of high-risk customers")
    processing_time: float = Field(..., ge=0.0, description="Total processing time")
    batch_timestamp: datetime = Field(default_factory=datetime.utcnow, description="Batch processing timestamp")

    class Config:
        schema_extra = {
            "example": {
                "predictions": [
                    {
                        "customer_id": "CUST_001",
                        "churn_probability": 0.23,
                        "churn_prediction": False,
                        "confidence_score": 0.54
                    }
                ],
                "total_customers": 1,
                "average_churn_probability": 0.23,
                "high_risk_customers": 0,
                "processing_time": 0.15,
                "batch_timestamp": "2023-01-01T10:00:00Z"
            }
        }

class PredictionExplanation(BaseModel):
    """
    Model for prediction explanations.
    """
    customer_id: str = Field(..., description="Customer identifier")
    prediction: PredictionResult = Field(..., description="Original prediction")
    feature_importance: Dict[str, float] = Field(..., description="Feature importance scores")
    key_factors: List[str] = Field(..., description="Key factors influencing prediction")
    counterfactuals: Optional[List[Dict[str, Any]]] = Field(None, description="What-if scenarios")
    explanation_text: str = Field(..., description="Human-readable explanation")
    explained_at: datetime = Field(default_factory=datetime.utcnow, description="Explanation timestamp")

    class Config:
        schema_extra = {
            "example": {
                "customer_id": "CUST_001",
                "prediction": {
                    "customer_id": "CUST_001",
                    "churn_probability": 0.23,
                    "churn_prediction": False,
                    "confidence_score": 0.54
                },
                "feature_importance": {
                    "tenure": 0.35,
                    "monthly_charges": 0.28,
                    "contract_type": 0.22
                },
                "key_factors": ["tenure", "monthly_charges"],
                "counterfactuals": [
                    {
                        "scenario": "lower_monthly_charges",
                        "change": {"monthly_charges": -10},
                        "new_probability": 0.18
                    }
                ],
                "explanation_text": "Customer has low churn risk due to long tenure and reasonable charges",
                "explained_at": "2023-01-01T10:00:00Z"
            }
        }

class ModelMetrics(BaseModel):
    """
    Model for evaluation metrics.
    """
    accuracy: float = Field(..., ge=0.0, le=1.0, description="Model accuracy")
    precision: float = Field(..., ge=0.0, le=1.0, description="Model precision")
    recall: float = Field(..., ge=0.0, le=1.0, description="Model recall")
    f1_score: float = Field(..., ge=0.0, le=1.0, description="F1 score")
    auc_score: Optional[float] = Field(None, ge=0.0, le=1.0, description="AUC score")
    confusion_matrix: Optional[List[List[int]]] = Field(None, description="Confusion matrix")
    calculated_at: datetime = Field(default_factory=datetime.utcnow, description="Metrics calculation timestamp")

    class Config:
        schema_extra = {
            "example": {
                "accuracy": 0.85,
                "precision": 0.78,
                "recall": 0.72,
                "f1_score": 0.75,
                "auc_score": 0.82,
                "confusion_matrix": [[850, 50], [150, 200]],
                "calculated_at": "2023-01-01T10:00:00Z"
            }
        }

class PredictionAnalytics(BaseModel):
    """
    Model for prediction analytics and statistics.
    """
    total_predictions: int = Field(..., ge=0, description="Total predictions made")
    churn_rate_distribution: Dict[str, int] = Field(..., description="Distribution of churn rates")
    confidence_distribution: Dict[str, int] = Field(..., description="Distribution of confidence scores")
    top_risk_factors: List[str] = Field(..., description="Most common risk factors")
    prediction_trends: Optional[Dict[str, Any]] = Field(None, description="Prediction trends over time")
    analytics_period: str = Field(..., description="Analytics period")
    generated_at: datetime = Field(default_factory=datetime.utcnow, description="Analytics generation timestamp")

    class Config:
        schema_extra = {
            "example": {
                "total_predictions": 10000,
                "churn_rate_distribution": {"low": 7000, "medium": 2000, "high": 1000},
                "confidence_distribution": {"high": 6000, "medium": 3000, "low": 1000},
                "top_risk_factors": ["high_monthly_charges", "short_tenure", "month_to_month_contract"],
                "prediction_trends": {
                    "daily_average": 0.23,
                    "weekly_trend": "stable"
                },
                "analytics_period": "last_30_days",
                "generated_at": "2023-01-01T10:00:00Z"
            }
        }
