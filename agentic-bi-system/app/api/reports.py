"""
Reports API router for Agentic Business Intelligence System.

Handles generation of business reports and dashboards.
"""

import logging
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional, List
from app.agents.orchestrator import orchestrator
from app.models.report_model import ReportRequest, ReportResponse
from app.utils.logger import logger

router = APIRouter()

@router.post("/", response_model=ReportResponse)
async def generate_report(request: ReportRequest):
    """
    Generate a business report.

    Args:
        request: Report generation request.

    Returns:
        ReportResponse: Generated report.
    """
    try:
        if not request.title:
            raise HTTPException(status_code=400, detail="Report title is required")

        logger.info(f"Generating report: {request.title}")

        # Generate report through orchestrator
        report = await orchestrator.generate_report(
            title=request.title,
            sections=request.sections,
            data_sources=request.data_sources,
            format=request.format
        )

        logger.info(f"Report generated with {len(report.get('sections', []))} sections")

        return ReportResponse(
            title=request.title,
            sections=report.get('sections', []),
            format=request.format,
            generated_at=report.get('timestamp'),
            metadata=report.get('metadata', {})
        )

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error generating report: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail="Failed to generate report")

@router.get("/{report_id}")
async def get_report(report_id: str):
    """
    Get a specific report by ID.

    Args:
        report_id: Unique identifier for the report.

    Returns:
        Dict with report details.
    """
    try:
        # In production, fetch from database
        return {
            "report_id": report_id,
            "error": "Report not found"
        }
    except Exception as e:
        logger.error(f"Error getting report {report_id}: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail="Failed to get report")

@router.get("/")
async def list_reports(limit: int = 20, offset: int = 0):
    """
    List available reports.

    Args:
        limit: Maximum number of reports to return.
        offset: Number of reports to skip.

    Returns:
        Dict with reports list.
    """
    try:
        # In production, query database
        return {
            "reports": [],
            "total": 0,
            "limit": limit,
            "offset": offset
        }
    except Exception as e:
        logger.error(f"Error listing reports: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail="Failed to list reports")

@router.post("/export/{report_id}")
async def export_report(report_id: str, format: str = "pdf"):
    """
    Export a report in the specified format.

    Args:
        report_id: ID of the report to export.
        format: Export format (pdf, docx, html).

    Returns:
        Dict with export information.
    """
    try:
        supported_formats = ["pdf", "docx", "html"]
        if format not in supported_formats:
            raise HTTPException(
                status_code=400, 
                detail=f"Unsupported format. Supported: {', '.join(supported_formats)}"
            )

        # In production, generate and return file
        return {
            "report_id": report_id,
            "format": format,
            "status": "export_queued",
            "message": f"Report export to {format} has been queued"
        }

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error exporting report {report_id}: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail="Failed to export report")

@router.get("/templates")
async def get_report_templates():
    """
    Get available report templates.

    Returns:
        Dict with report templates.
    """
    return {
        "templates": [
            {
                "id": "executive_summary",
                "name": "Executive Summary",
                "description": "High-level business overview"
            },
            {
                "id": "detailed_analysis",
                "name": "Detailed Analysis",
                "description": "In-depth data analysis report"
            },
            {
                "id": "performance_dashboard",
                "name": "Performance Dashboard",
                "description": "Key performance indicators dashboard"
            }
        ]
    }
