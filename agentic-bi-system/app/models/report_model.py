"""
Models for reports in Agentic Business Intelligence System.

Pydantic models for business reports and dashboards.
"""

from pydantic import BaseModel, Field
from typing import Optional, Dict, Any, List
from datetime import datetime

class ReportRequest(BaseModel):
    """
    Model for report generation requests.
    """
    title: str = Field(..., description="Report title")
    sections: List[str] = Field(..., description="Sections to include in the report")
    data_sources: List[str] = Field(..., description="Data sources to use")
    format: str = Field("pdf", description="Report output format")
    parameters: Optional[Dict[str, Any]] = Field(None, description="Additional report parameters")
    include_charts: Optional[bool] = Field(True, description="Whether to include charts")
    executive_summary: Optional[bool] = Field(True, description="Whether to include executive summary")

    class Config:
        schema_extra = {
            "example": {
                "title": "Q4 Sales Performance Report",
                "sections": ["executive_summary", "sales_trends", "customer_analysis", "recommendations"],
                "data_sources": ["sales_db", "customer_db"],
                "format": "pdf",
                "parameters": {"time_range": "Q4_2023"},
                "include_charts": True,
                "executive_summary": True
            }
        }

class ReportSection(BaseModel):
    """
    Model for individual report sections.
    """
    title: str = Field(..., description="Section title")
    content: str = Field(..., description="Section content")
    charts: Optional[List[Dict[str, Any]]] = Field(None, description="Charts in this section")
    data_tables: Optional[List[Dict[str, Any]]] = Field(None, description="Data tables in this section")
    insights: Optional[List[str]] = Field(None, description="Key insights for this section")

    class Config:
        schema_extra = {
            "example": {
                "title": "Sales Trends",
                "content": "Sales have shown consistent growth over the quarter...",
                "charts": [
                    {
                        "type": "line_chart",
                        "title": "Monthly Sales",
                        "data": {"x": ["Jan", "Feb", "Mar"], "y": [1000, 1200, 1500]}
                    }
                ],
                "data_tables": [
                    {
                        "title": "Sales by Product",
                        "data": [["Product A", 500], ["Product B", 700]]
                    }
                ],
                "insights": ["Sales growth of 25% YoY", "Product B outperforming expectations"]
            }
        }

class ReportResponse(BaseModel):
    """
    Model for report generation responses.
    """
    title: str = Field(..., description="Report title")
    sections: List[ReportSection] = Field(..., description="Report sections")
    format: str = Field(..., description="Report format")
    generated_at: datetime = Field(default_factory=datetime.utcnow, description="Generation timestamp")
    metadata: Optional[Dict[str, Any]] = Field(None, description="Report metadata")

    class Config:
        schema_extra = {
            "example": {
                "title": "Q4 Sales Report",
                "sections": [
                    {
                        "title": "Executive Summary",
                        "content": "This quarter showed strong performance...",
                        "insights": ["Revenue up 15%", "Customer satisfaction improved"]
                    }
                ],
                "format": "pdf",
                "generated_at": "2023-01-01T10:00:00Z",
                "metadata": {
                    "author": "BI System",
                    "page_count": 12,
                    "data_sources": ["sales_db"]
                }
            }
        }

class Dashboard(BaseModel):
    """
    Model for business dashboards.
    """
    title: str = Field(..., description="Dashboard title")
    description: Optional[str] = Field(None, description="Dashboard description")
    charts: List[Dict[str, Any]] = Field(..., description="Charts in the dashboard")
    layout: Dict[str, Any] = Field(..., description="Dashboard layout configuration")
    filters: Optional[Dict[str, Any]] = Field(None, description="Dashboard filters")
    refresh_interval: Optional[int] = Field(None, description="Auto-refresh interval in seconds")
    created_at: datetime = Field(default_factory=datetime.utcnow, description="Creation timestamp")

    class Config:
        schema_extra = {
            "example": {
                "title": "Sales Performance Dashboard",
                "description": "Real-time sales metrics and KPIs",
                "charts": [
                    {
                        "type": "bar_chart",
                        "title": "Monthly Sales",
                        "position": {"x": 0, "y": 0, "width": 6, "height": 4}
                    }
                ],
                "layout": {"columns": 12, "rows": 8},
                "filters": {"date_range": "last_30_days", "region": "all"},
                "refresh_interval": 300,
                "created_at": "2023-01-01T10:00:00Z"
            }
        }

class ReportTemplate(BaseModel):
    """
    Model for report templates.
    """
    template_id: str = Field(..., description="Template identifier")
    name: str = Field(..., description="Template name")
    description: str = Field(..., description="Template description")
    sections: List[str] = Field(..., description="Default sections")
    default_format: str = Field(..., description="Default output format")
    category: str = Field(..., description="Report category")
    is_active: bool = Field(True, description="Whether template is active")

    class Config:
        schema_extra = {
            "example": {
                "template_id": "monthly_sales",
                "name": "Monthly Sales Report",
                "description": "Standard monthly sales performance report",
                "sections": ["executive_summary", "sales_metrics", "trends", "recommendations"],
                "default_format": "pdf",
                "category": "sales",
                "is_active": True
            }
        }
