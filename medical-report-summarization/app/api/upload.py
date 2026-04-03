"""
Upload API router for Medical Report Summarization.

Handles file uploads for medical reports.
"""

import logging
import os
from fastapi import APIRouter, File, UploadFile, HTTPException
from typing import List
from app.services.ocr_service import ocr_service
from app.utils.logger import logger
from app.utils.config import settings

router = APIRouter()

ALLOWED_EXTENSIONS = {'.pdf', '.jpg', '.jpeg', '.png', '.txt'}
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB

def validate_file(file: UploadFile) -> None:
    """
    Validate uploaded file.

    Args:
        file: The uploaded file.

    Raises:
        HTTPException: If file is invalid.
    """
    # Check file extension
    _, ext = os.path.splitext(file.filename)
    if ext.lower() not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400, 
            detail=f"File type not allowed. Allowed types: {', '.join(ALLOWED_EXTENSIONS)}"
        )

    # Check file size
    if file.size and file.size > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=400, 
            detail=f"File too large. Maximum size: {MAX_FILE_SIZE} bytes"
        )

@router.post("/")
async def upload_report(file: UploadFile = File(...)):
    """
    Upload a medical report file.

    Args:
        file: The uploaded file.

    Returns:
        Dict with upload information.
    """
    try:
        validate_file(file)

        content = await file.read()
        file_size = len(content)

        logger.info(f"File uploaded: {file.filename}, size: {file_size} bytes")

        # Extract text if it's an image/PDF
        if file.filename.lower().endswith(('.jpg', '.jpeg', '.png', '.pdf')):
            extracted_text = ocr_service.extract_text(content)
            text_length = len(extracted_text)
            logger.info(f"Text extracted from file, length: {text_length}")
        else:
            extracted_text = content.decode('utf-8', errors='ignore')
            text_length = len(extracted_text)

        return {
            "filename": file.filename,
            "size": file_size,
            "text_length": text_length,
            "status": "uploaded",
            "extracted_text_preview": extracted_text[:200] + "..." if len(extracted_text) > 200 else extracted_text
        }

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error uploading file: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail="Failed to upload file")

@router.post("/batch")
async def upload_batch_reports(files: List[UploadFile] = File(...)):
    """
    Upload multiple medical report files.

    Args:
        files: List of uploaded files.

    Returns:
        Dict with batch upload information.
    """
    try:
        if len(files) > 5:
            raise HTTPException(status_code=400, detail="Maximum 5 files per batch upload")

        results = []
        total_size = 0

        for file in files:
            validate_file(file)
            content = await file.read()
            total_size += len(content)

            if file.filename.lower().endswith(('.jpg', '.jpeg', '.png', '.pdf')):
                extracted_text = ocr_service.extract_text(content)
            else:
                extracted_text = content.decode('utf-8', errors='ignore')

            results.append({
                "filename": file.filename,
                "size": len(content),
                "text_length": len(extracted_text),
                "status": "uploaded"
            })

        logger.info(f"Batch upload completed: {len(results)} files, total size: {total_size}")

        return {
            "files": results,
            "total_files": len(results),
            "total_size": total_size,
            "status": "batch_uploaded"
        }

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error in batch upload: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail="Failed to upload batch")

@router.get("/supported-formats")
async def get_supported_formats():
    """
    Get list of supported file formats.

    Returns:
        Dict with supported formats.
    """
    return {
        "formats": list(ALLOWED_EXTENSIONS),
        "max_file_size": MAX_FILE_SIZE,
        "max_batch_files": 5
    }
