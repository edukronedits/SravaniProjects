"""
Models for evaluation metrics.

Pydantic models for tracking and reporting evaluation metrics.
"""

from pydantic import BaseModel, Field
from typing import Optional, Dict, List
from datetime import datetime

class Metrics(BaseModel):
    """
    Model for evaluation metrics.
    """
    rouge_score: float = Field(..., ge=0.0, le=1.0, description="ROUGE score")
    bleu_score: float = Field(..., ge=0.0, le=1.0, description="BLEU score")
    clinical_accuracy: float = Field(..., ge=0.0, le=1.0, description="Clinical accuracy score")
    validation_score: float = Field(..., ge=0.0, le=1.0, description="Overall validation score")
    timestamp: datetime = Field(default_factory=datetime.utcnow, description="Metric timestamp")

    class Config:
        schema_extra = {
            "example": {
                "rouge_score": 0.75,
                "bleu_score": 0.70,
                "clinical_accuracy": 0.80,
                "validation_score": 0.78,
                "timestamp": "2023-01-01T10:00:00Z"
            }
        }

class BatchMetrics(BaseModel):
    """
    Model for batch evaluation metrics.
    """
    metrics: List[Metrics] = Field(..., description="List of individual metrics")
    average_scores: Dict[str, float] = Field(..., description="Average scores across batch")
    batch_size: int = Field(..., ge=0, description="Number of items in batch")
    processing_time: float = Field(..., ge=0.0, description="Total processing time")

    class Config:
        schema_extra = {
            "example": {
                "metrics": [
                    {
                        "rouge_score": 0.75,
                        "bleu_score": 0.70,
                        "clinical_accuracy": 0.80,
                        "validation_score": 0.78
                    }
                ],
                "average_scores": {
                    "rouge_score": 0.75,
                    "bleu_score": 0.70,
                    "clinical_accuracy": 0.80,
                    "validation_score": 0.78
                },
                "batch_size": 1,
                "processing_time": 1.5
            }
        }

class PerformanceMetrics(BaseModel):
    """
    Model for system performance metrics.
    """
    request_count: int = Field(..., ge=0, description="Total number of requests")
    average_response_time: float = Field(..., ge=0.0, description="Average response time in seconds")
    error_rate: float = Field(..., ge=0.0, le=1.0, description="Error rate (0-1)")
    throughput: float = Field(..., ge=0.0, description="Requests per second")
    uptime_percentage: float = Field(..., ge=0.0, le=100.0, description="Uptime percentage")
    timestamp: datetime = Field(default_factory=datetime.utcnow, description="Metric timestamp")

    class Config:
        schema_extra = {
            "example": {
                "request_count": 1000,
                "average_response_time": 2.5,
                "error_rate": 0.02,
                "throughput": 10.5,
                "uptime_percentage": 99.5,
                "timestamp": "2023-01-01T10:00:00Z"
            }
        }

class QualityMetrics(BaseModel):
    """
    Model for summary quality metrics.
    """
    average_confidence: float = Field(..., ge=0.0, le=1.0, description="Average confidence score")
    quality_distribution: Dict[str, int] = Field(..., description="Distribution of quality levels")
    improvement_rate: float = Field(..., description="Rate of quality improvement")
    top_issues: List[str] = Field(..., description="Most common quality issues")
    timestamp: datetime = Field(default_factory=datetime.utcnow, description="Metric timestamp")

    class Config:
        schema_extra = {
            "example": {
                "average_confidence": 0.82,
                "quality_distribution": {"high": 70, "medium": 25, "low": 5},
                "improvement_rate": 0.05,
                "top_issues": ["incomplete_sentences", "missing_key_info"],
                "timestamp": "2023-01-01T10:00:00Z"
            }
        }

class MetricsReport(BaseModel):
    """
    Model for comprehensive metrics report.
    """
    performance: PerformanceMetrics
    quality: QualityMetrics
    period: str = Field(..., description="Reporting period")
    generated_at: datetime = Field(default_factory=datetime.utcnow, description="Report generation time")

    class Config:
        schema_extra = {
            "example": {
                "performance": {
                    "request_count": 1000,
                    "average_response_time": 2.5,
                    "error_rate": 0.02,
                    "throughput": 10.5,
                    "uptime_percentage": 99.5
                },
                "quality": {
                    "average_confidence": 0.82,
                    "quality_distribution": {"high": 70, "medium": 25, "low": 5},
                    "improvement_rate": 0.05,
                    "top_issues": ["incomplete_sentences"]
                },
                "period": "2023-01",
                "generated_at": "2023-01-01T10:00:00Z"
            }
        }
