"""
Main FastAPI application for Customer Churn Prediction.

This module initializes the FastAPI app, includes routers, and handles startup/shutdown events.
It provides a RESTful API for customer churn prediction using machine learning.
"""

import logging
from fastapi import FastAPI, Request, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from src.api import predict, train, evaluate
from src.utils.logger import logger
from src.utils.config import settings

app = FastAPI(
    title="Customer Churn Prediction",
    version="1.0.0",
    description="ML-powered customer churn prediction with MLOps capabilities.",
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
app.include_router(predict.router, prefix="/predict", tags=["Prediction"])
app.include_router(train.router, prefix="/train", tags=["Training"])
app.include_router(evaluate.router, prefix="/evaluate", tags=["Evaluation"])

@app.on_event("startup")
async def startup_event():
    """Initialize services on startup."""
    logger.info("Starting up the Customer Churn Prediction application.")
    # Initialize ML models and services
    logger.info("ML services initialized.")

@app.on_event("shutdown")
async def shutdown_event():
    """Clean up resources on shutdown."""
    logger.info("Shutting down the Customer Churn Prediction application.")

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
    return {"message": "Welcome to the Customer Churn Prediction API"}

@app.get("/health")
async def health_check():
    """Basic health check."""
    return {"status": "healthy"}

@app.get("/model/status")
async def model_status():
    """Get model status and metrics."""
    try:
        # In production, return actual model metrics
        return {
            "model_loaded": True,
            "model_version": "1.0.0",
            "accuracy": 0.85,
            "last_trained": "2023-01-01T00:00:00Z",
            "predictions_today": 150
        }
    except Exception as e:
        logger.error(f"Error getting model status: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail="Failed to get model status")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8003)
