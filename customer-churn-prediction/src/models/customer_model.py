"""
Models for customer data in Customer Churn Prediction.

Pydantic models for customer information and features.
"""

from pydantic import BaseModel, Field, validator
from typing import Optional
from datetime import datetime

class CustomerData(BaseModel):
    """
    Model for customer data used in churn prediction.
    """
    customer_id: str = Field(..., description="Unique customer identifier")
    tenure: int = Field(..., ge=0, le=100, description="Customer tenure in months")
    monthly_charges: float = Field(..., ge=0.0, description="Monthly charges")
    total_charges: float = Field(..., ge=0.0, description="Total charges")
    contract_type: str = Field(..., description="Contract type (month-to-month, one-year, two-year)")
    internet_service: str = Field(..., description="Internet service type")
    payment_method: str = Field(..., description="Payment method")
    senior_citizen: bool = Field(False, description="Whether customer is a senior citizen")
    dependents: bool = Field(False, description="Whether customer has dependents")
    phone_service: Optional[bool] = Field(None, description="Whether customer has phone service")
    multiple_lines: Optional[bool] = Field(None, description="Whether customer has multiple lines")
    online_security: Optional[bool] = Field(None, description="Whether customer has online security")
    online_backup: Optional[bool] = Field(None, description="Whether customer has online backup")
    device_protection: Optional[bool] = Field(None, description="Whether customer has device protection")
    tech_support: Optional[bool] = Field(None, description="Whether customer has tech support")
    streaming_tv: Optional[bool] = Field(None, description="Whether customer has streaming TV")
    streaming_movies: Optional[bool] = Field(None, description="Whether customer has streaming movies")
    paperless_billing: Optional[bool] = Field(None, description="Whether customer uses paperless billing")

    @validator('contract_type')
    def validate_contract_type(cls, v):
        valid_types = ['month-to-month', 'one year', 'two year']
        if v.lower() not in valid_types:
            raise ValueError(f'Contract type must be one of: {valid_types}')
        return v.lower()

    @validator('internet_service')
    def validate_internet_service(cls, v):
        valid_services = ['dsl', 'fiber optic', 'no']
        if v.lower() not in valid_services:
            raise ValueError(f'Internet service must be one of: {valid_services}')
        return v.lower()

    @validator('payment_method')
    def validate_payment_method(cls, v):
        valid_methods = ['electronic check', 'mailed check', 'bank transfer', 'credit card']
        if v.lower() not in valid_methods:
            raise ValueError(f'Payment method must be one of: {valid_methods}')
        return v.lower()

    class Config:
        schema_extra = {
            "example": {
                "customer_id": "CUST_001",
                "tenure": 24,
                "monthly_charges": 65.50,
                "total_charges": 1572.00,
                "contract_type": "one year",
                "internet_service": "fiber optic",
                "payment_method": "credit card",
                "senior_citizen": False,
                "dependents": True,
                "phone_service": True,
                "multiple_lines": False,
                "online_security": True,
                "online_backup": True,
                "device_protection": False,
                "tech_support": True,
                "streaming_tv": False,
                "streaming_movies": True,
                "paperless_billing": True
            }
        }

class CustomerBatch(BaseModel):
    """
    Model for batch customer data processing.
    """
    customers: list[CustomerData] = Field(..., max_items=100, description="List of customer data")
    batch_id: Optional[str] = Field(None, description="Batch identifier")

    class Config:
        schema_extra = {
            "example": {
                "customers": [
                    {
                        "customer_id": "CUST_001",
                        "tenure": 24,
                        "monthly_charges": 65.50,
                        "total_charges": 1572.00,
                        "contract_type": "one year",
                        "internet_service": "fiber optic",
                        "payment_method": "credit card",
                        "senior_citizen": False,
                        "dependents": True
                    }
                ],
                "batch_id": "batch_001"
            }
        }

class CustomerProfile(BaseModel):
    """
    Model for customer profile information.
    """
    customer_id: str
    profile_data: dict = Field(..., description="Customer profile information")
    risk_score: Optional[float] = Field(None, ge=0.0, le=1.0, description="Customer risk score")
    segment: Optional[str] = Field(None, description="Customer segment")
    last_updated: datetime = Field(default_factory=datetime.utcnow, description="Last profile update")

    class Config:
        schema_extra = {
            "example": {
                "customer_id": "CUST_001",
                "profile_data": {
                    "demographics": {"age": 35, "income": 75000},
                    "behavior": {"login_frequency": "daily", "support_tickets": 2}
                },
                "risk_score": 0.25,
                "segment": "loyal_customer",
                "last_updated": "2023-01-01T10:00:00Z"
            }
        }

class CustomerFeatures(BaseModel):
    """
    Model for extracted customer features.
    """
    customer_id: str
    features: dict = Field(..., description="Extracted features")
    feature_importance: Optional[dict] = Field(None, description="Feature importance scores")
    preprocessing_applied: list[str] = Field(..., description="Preprocessing steps applied")
    extracted_at: datetime = Field(default_factory=datetime.utcnow, description="Feature extraction timestamp")

    class Config:
        schema_extra = {
            "example": {
                "customer_id": "CUST_001",
                "features": {
                    "tenure_normalized": 0.24,
                    "monthly_charges_log": 4.18,
                    "contract_encoded": [0, 1, 0],
                    "internet_encoded": [0, 0, 1]
                },
                "feature_importance": {
                    "tenure": 0.35,
                    "monthly_charges": 0.28,
                    "contract_type": 0.22
                },
                "preprocessing_applied": ["normalization", "encoding", "scaling"],
                "extracted_at": "2023-01-01T10:00:00Z"
            }
        }
