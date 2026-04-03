"""
Models for insights in Agentic Business Intelligence System.

Pydantic models for business insights and analysis.
"""

from pydantic import BaseModel, Field
from typing import Optional, Dict, Any, List
from datetime import datetime

class InsightRequest(BaseModel):
    """
    Model for insight generation requests.
    """
    data_source: Optional[str] = Field(None, description="Source of data to analyze")
    query: Optional[str] = Field(None, description="Specific query for insights")
    insight_type: Optional[str] = Field("general", description="Type of insights to generate")
    parameters: Optional[Dict[str, Any]] = Field(None, description="Additional parameters")
    max_insights: Optional[int] = Field(10, ge=1, le=50, description="Maximum number of insights to generate")

    class Config:
        schema_extra = {
            "example": {
                "data_source": "sales_database",
                "query": "Analyze customer behavior",
                "insight_type": "behavioral",
                "parameters": {"time_range": "last_30_days"},
                "max_insights": 15
            }
        }

class Insight(BaseModel):
    """
    Model for individual business insights.
    """
    title: str = Field(..., description="Insight title")
    description: str = Field(..., description="Detailed description of the insight")
    confidence: float = Field(..., ge=0.0, le=1.0, description="Confidence score for the insight")
    insight_type: str = Field(..., description="Type/category of insight")
    data_points: Optional[List[Dict[str, Any]]] = Field(None, description="Supporting data points")
    recommendations: Optional[List[str]] = Field(None, description="Actionable recommendations")
    impact: Optional[str] = Field(None, description="Potential business impact")
    timestamp: datetime = Field(default_factory=datetime.utcnow, description="Insight generation timestamp")

    class Config:
        schema_extra = {
            "example": {
                "title": "Sales Peak on Weekends",
                "description": "Sales increase by 35% on Saturdays and Sundays compared to weekdays",
                "confidence": 0.92,
                "insight_type": "trend",
                "data_points": [
                    {"day": "Saturday", "sales_increase": 0.35},
                    {"day": "Sunday", "sales_increase": 0.32}
                ],
                "recommendations": [
                    "Increase weekend staffing",
                    "Run weekend promotions"
                ],
                "impact": "high",
                "timestamp": "2023-01-01T10:00:00Z"
            }
        }

class InsightResponse(BaseModel):
    """
    Model for insight generation responses.
    """
    insights: List[Insight] = Field(..., description="List of generated insights")
    data_source: Optional[str] = Field(None, description="Data source used")
    insight_type: str = Field(..., description="Type of insights generated")
    confidence_score: float = Field(..., ge=0.0, le=1.0, description="Overall confidence score")
    generated_at: datetime = Field(default_factory=datetime.utcnow, description="Response generation timestamp")
    metadata: Optional[Dict[str, Any]] = Field(None, description="Additional metadata")

    class Config:
        schema_extra = {
            "example": {
                "insights": [
                    {
                        "title": "Customer Retention Issue",
                        "description": "Customer churn rate increased by 12% this month",
                        "confidence": 0.88,
                        "insight_type": "risk"
                    }
                ],
                "data_source": "customer_database",
                "insight_type": "retention",
                "confidence_score": 0.85,
                "generated_at": "2023-01-01T10:00:00Z",
                "metadata": {"processing_time": 3.2, "data_points_analyzed": 5000}
            }
        }

class InsightValidation(BaseModel):
    """
    Model for insight validation results.
    """
    insight_id: str = Field(..., description="Unique insight identifier")
    is_valid: bool = Field(..., description="Whether the insight passes validation")
    validation_score: float = Field(..., ge=0.0, le=1.0, description="Validation score")
    issues: Optional[List[str]] = Field(None, description="Validation issues found")
    suggestions: Optional[List[str]] = Field(None, description="Improvement suggestions")
    validated_at: datetime = Field(default_factory=datetime.utcnow, description="Validation timestamp")

    class Config:
        schema_extra = {
            "example": {
                "insight_id": "i_001",
                "is_valid": True,
                "validation_score": 0.91,
                "issues": [],
                "suggestions": ["Add more specific metrics"],
                "validated_at": "2023-01-01T10:00:00Z"
            }
        }

class InsightAnalytics(BaseModel):
    """
    Model for insight analytics and metrics.
    """
    total_insights: int = Field(..., ge=0, description="Total number of insights generated")
    average_confidence: float = Field(..., ge=0.0, le=1.0, description="Average confidence score")
    insight_types: Dict[str, int] = Field(..., description="Distribution of insight types")
    top_insights: List[str] = Field(..., description="Most valuable insights")
    validation_rate: float = Field(..., ge=0.0, le=1.0, description="Rate of valid insights")
    impact_distribution: Dict[str, int] = Field(..., description="Distribution of insight impacts")

    class Config:
        schema_extra = {
            "example": {
                "total_insights": 500,
                "average_confidence": 0.84,
                "insight_types": {"trend": 200, "risk": 150, "opportunity": 150},
                "top_insights": ["Sales peak on weekends", "Customer churn increase"],
                "validation_rate": 0.92,
                "impact_distribution": {"high": 100, "medium": 300, "low": 100}
            }
        }
