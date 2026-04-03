"""
Models for medical reports.

Pydantic models for report input and processing.
"""

from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime

class ReportInput(BaseModel):
    """
    Model for medical report input.
    """
    text: str = Field(..., min_length=10, max_length=100000, description="The medical report text")
    patient_id: Optional[str] = Field(None, description="Patient identifier")
    report_type: Optional[str] = Field(None, description="Type of medical report")
    metadata: Optional[dict] = Field(None, description="Additional metadata")

    class Config:
        schema_extra = {
            "example": {
                "text": "Patient presents with fever and cough. Blood pressure 120/80. Prescribed antibiotics.",
                "patient_id": "P12345",
                "report_type": "consultation",
                "metadata": {"doctor": "Dr. Smith", "date": "2023-01-01"}
            }
        }

class ReportMetadata(BaseModel):
    """
    Model for report metadata.
    """
    patient_id: Optional[str]
    report_type: str
    created_at: datetime
    updated_at: datetime
    source: str  # e.g., "upload", "api"
    file_size: Optional[int]

    class Config:
        schema_extra = {
            "example": {
                "patient_id": "P12345",
                "report_type": "discharge_summary",
                "created_at": "2023-01-01T10:00:00Z",
                "updated_at": "2023-01-01T10:00:00Z",
                "source": "upload",
                "file_size": 1024
            }
        }

class ProcessedReport(BaseModel):
    """
    Model for processed medical report.
    """
    original_text: str
    normalized_text: str
    extracted_entities: dict
    readability_score: float
    metadata: ReportMetadata

    class Config:
        schema_extra = {
            "example": {
                "original_text": "Pt has fever 101F",
                "normalized_text": "patient has fever 101 fahrenheit",
                "extracted_entities": {"measurements": ["101F"], "symptoms": ["fever"]},
                "readability_score": 0.85,
                "metadata": {
                    "patient_id": "P12345",
                    "report_type": "consultation",
                    "created_at": "2023-01-01T10:00:00Z",
                    "updated_at": "2023-01-01T10:00:00Z",
                    "source": "api",
                    "file_size": None
                }
            }
        }

class ReportBatch(BaseModel):
    """
    Model for batch report processing.
    """
    reports: List[ReportInput] = Field(..., max_items=10, description="List of reports to process")
    batch_id: Optional[str] = Field(None, description="Batch identifier")

    class Config:
        schema_extra = {
            "example": {
                "reports": [
                    {
                        "text": "Patient with headache and nausea.",
                        "patient_id": "P1"
                    },
                    {
                        "text": "Blood test shows high cholesterol.",
                        "patient_id": "P2"
                    }
                ],
                "batch_id": "batch_001"
            }
        }
