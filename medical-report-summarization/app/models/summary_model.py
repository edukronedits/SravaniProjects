"""
Models for summary outputs.

Pydantic models for summarization results.
"""

from pydantic import BaseModel, Field
from typing import Optional, Dict, List
from datetime import datetime

class SummaryOutput(BaseModel):
    """
    Model for summarization output.
    """
    summary: str = Field(..., description="The generated summary text")
    confidence_score: float = Field(..., ge=0.0, le=1.0, description="Confidence score of the summary")
    original_length: int = Field(..., ge=0, description="Length of original text")
    summary_length: int = Field(..., ge=0, description="Length of summary text")
    processing_time: Optional[float] = Field(None, description="Time taken to generate summary")
    timestamp: datetime = Field(default_factory=datetime.utcnow, description="Generation timestamp")

    class Config:
        schema_extra = {
            "example": {
                "summary": "Patient presents with fever and cough. Vital signs stable. Prescribed antibiotics.",
                "confidence_score": 0.85,
                "original_length": 500,
                "summary_length": 120,
                "processing_time": 2.5,
                "timestamp": "2023-01-01T10:00:00Z"
            }
        }

class DetailedSummaryOutput(BaseModel):
    """
    Model for detailed summarization output with additional information.
    """
    summary: str
    confidence_score: float
    entities: Dict[str, List[str]] = Field(..., description="Extracted medical entities")
    readability_score: float = Field(..., ge=0.0, le=1.0, description="Readability score of summary")
    compression_ratio: float = Field(..., ge=0.0, description="Compression ratio")
    key_sentences: List[str] = Field(..., description="Key sentences used in summary")
    metadata: Optional[Dict[str, str]] = Field(None, description="Additional metadata")

    class Config:
        schema_extra = {
            "example": {
                "summary": "Patient with respiratory symptoms prescribed antibiotics.",
                "confidence_score": 0.90,
                "entities": {
                    "symptoms": ["cough", "fever"],
                    "medications": ["antibiotics"],
                    "measurements": ["101F"]
                },
                "readability_score": 0.88,
                "compression_ratio": 0.25,
                "key_sentences": [
                    "Patient presents with fever and cough.",
                    "Prescribed antibiotics for treatment."
                ],
                "metadata": {"model_version": "1.0", "processing_method": "extractive"}
            }
        }

class SummaryBatchOutput(BaseModel):
    """
    Model for batch summarization output.
    """
    summaries: List[SummaryOutput] = Field(..., description="List of generated summaries")
    batch_id: str = Field(..., description="Batch identifier")
    total_processed: int = Field(..., ge=0, description="Total number of reports processed")
    average_confidence: float = Field(..., ge=0.0, le=1.0, description="Average confidence score")
    processing_time: float = Field(..., ge=0.0, description="Total processing time")

    class Config:
        schema_extra = {
            "example": {
                "summaries": [
                    {
                        "summary": "Patient with fever prescribed medication.",
                        "confidence_score": 0.85,
                        "original_length": 300,
                        "summary_length": 50
                    }
                ],
                "batch_id": "batch_001",
                "total_processed": 1,
                "average_confidence": 0.85,
                "processing_time": 1.2
            }
        }

class SummaryEvaluation(BaseModel):
    """
    Model for summary evaluation results.
    """
    summary_id: str = Field(..., description="Unique identifier for the summary")
    scores: Dict[str, float] = Field(..., description="Evaluation scores")
    feedback: str = Field(..., description="Human-readable feedback")
    is_approved: bool = Field(..., description="Whether the summary meets quality standards")

    class Config:
        schema_extra = {
            "example": {
                "summary_id": "sum_001",
                "scores": {
                    "validation_score": 0.85,
                    "rouge_score": 0.75,
                    "clinical_accuracy": 0.80
                },
                "feedback": "Good summary with accurate clinical information",
                "is_approved": True
            }
        }
