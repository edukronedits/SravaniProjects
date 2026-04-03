"""
Models for query processing in Agentic Business Intelligence System.

Pydantic models for queries and responses.
"""

from pydantic import BaseModel, Field
from typing import Optional, Dict, Any, List
from datetime import datetime

class QueryRequest(BaseModel):
    """
    Model for business query requests.
    """
    query: str = Field(..., min_length=3, max_length=1000, description="Natural language business query")
    context: Optional[Dict[str, Any]] = Field(None, description="Additional context for the query")
    max_results: Optional[int] = Field(10, ge=1, le=100, description="Maximum number of results to return")
    timeout: Optional[float] = Field(30.0, ge=1.0, le=300.0, description="Query timeout in seconds")

    class Config:
        schema_extra = {
            "example": {
                "query": "What are the sales trends for the last quarter?",
                "context": {"department": "sales", "time_range": "Q4_2023"},
                "max_results": 20,
                "timeout": 60.0
            }
        }

class QueryResponse(BaseModel):
    """
    Model for query processing responses.
    """
    query: str = Field(..., description="Original query")
    result: Dict[str, Any] = Field(..., description="Query execution results")
    confidence_score: float = Field(..., ge=0.0, le=1.0, description="Confidence in the results")
    processing_time: float = Field(..., ge=0.0, description="Time taken to process query")
    timestamp: datetime = Field(default_factory=datetime.utcnow, description="Response timestamp")

    class Config:
        schema_extra = {
            "example": {
                "query": "What are the sales trends?",
                "result": {
                    "type": "trend_analysis",
                    "data": {"trend": "increasing", "percentage": 15.5},
                    "insights": ["Sales are trending upward"]
                },
                "confidence_score": 0.85,
                "processing_time": 2.3,
                "timestamp": "2023-01-01T10:00:00Z"
            }
        }

class QueryHistory(BaseModel):
    """
    Model for query history entries.
    """
    query_id: str = Field(..., description="Unique query identifier")
    query: str = Field(..., description="Query text")
    result_summary: str = Field(..., description="Summary of results")
    confidence_score: float = Field(..., description="Result confidence")
    processing_time: float = Field(..., description="Processing time")
    timestamp: datetime = Field(..., description="Query timestamp")
    user_id: Optional[str] = Field(None, description="User who made the query")

    class Config:
        schema_extra = {
            "example": {
                "query_id": "q_001",
                "query": "Sales performance analysis",
                "result_summary": "Sales increased by 15% this quarter",
                "confidence_score": 0.88,
                "processing_time": 3.2,
                "timestamp": "2023-01-01T10:00:00Z",
                "user_id": "user123"
            }
        }

class QueryAnalytics(BaseModel):
    """
    Model for query analytics and metrics.
    """
    total_queries: int = Field(..., ge=0, description="Total number of queries processed")
    average_processing_time: float = Field(..., ge=0.0, description="Average query processing time")
    average_confidence: float = Field(..., ge=0.0, le=1.0, description="Average confidence score")
    query_types: Dict[str, int] = Field(..., description="Distribution of query types")
    top_queries: List[str] = Field(..., description="Most frequent queries")
    error_rate: float = Field(..., ge=0.0, le=1.0, description="Query error rate")

    class Config:
        schema_extra = {
            "example": {
                "total_queries": 1000,
                "average_processing_time": 2.5,
                "average_confidence": 0.82,
                "query_types": {"trend_analysis": 300, "data_analysis": 400, "comparison": 300},
                "top_queries": ["sales trends", "customer analysis", "performance metrics"],
                "error_rate": 0.05
            }
        }

class QueryTemplate(BaseModel):
    """
    Model for query templates.
    """
    template_id: str = Field(..., description="Template identifier")
    name: str = Field(..., description="Template name")
    description: str = Field(..., description="Template description")
    template_text: str = Field(..., description="Template query text")
    parameters: List[str] = Field(..., description="Required parameters")
    category: str = Field(..., description="Query category")

    class Config:
        schema_extra = {
            "example": {
                "template_id": "sales_trend",
                "name": "Sales Trend Analysis",
                "description": "Analyze sales trends over a time period",
                "template_text": "What are the sales trends for {product} in {time_period}?",
                "parameters": ["product", "time_period"],
                "category": "trend_analysis"
            }
        }
