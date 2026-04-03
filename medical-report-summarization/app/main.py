"""
Main FastAPI application for Medical Report Summarization.

This module initializes the FastAPI app, includes routers, and handles startup/shutdown events.
It provides a RESTful API for medical report processing using generative AI.
"""

import logging
from fastapi import FastAPI, Request, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from app.api import summarize, upload, validate
from app.utils.logger import logger
from app.utils.config import settings

app = FastAPI(
    title="Medical Report Summarization",
    version="1.0.0",
    description="Provides AI-powered summarization of medical reports.",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify allowed origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(summarize.router, prefix="/summarize", tags=["Summarization"])
app.include_router(upload.router, prefix="/upload", tags=["Upload"])
app.include_router(validate.router, prefix="/validate", tags=["Validation"])

@app.on_event("startup")
async def startup_event():
    """Initialize services on startup."""
    logger.info("Starting up the Medical Report Summarization application.")
    # Initialize services if needed
    logger.info("Services initialized.")

@app.on_event("shutdown")
async def shutdown_event():
    """Clean up resources on shutdown."""
    logger.info("Shutting down the Medical Report Summarization application.")

@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    """Global exception handler for unhandled errors."""
    logger.error(f"Unhandled error: {exc}", exc_info=True)
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error"}
    )

@app.get("/")
async def root():
    """Root endpoint."""
    return {"message": "Welcome to the Medical Report Summarization API"}

@app.get("/health")
async def health_check():
    """Basic health check."""
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)
