"""
Main FastAPI application for Agentic Business Intelligence System.

This module initializes the FastAPI app, includes routers, and handles startup/shutdown events.
It provides a RESTful API for autonomous business intelligence using agentic AI.
"""

import logging
from fastapi import FastAPI, Request, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from app.api import query, insights, reports
from app.utils.logger import logger
from app.utils.config import settings

app = FastAPI(
    title="Agentic Business Intelligence System",
    version="1.0.0",
    description="Autonomous business intelligence with agentic AI for query processing and insights.",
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
app.include_router(query.router, prefix="/query", tags=["Query"])
app.include_router(insights.router, prefix="/insights", tags=["Insights"])
app.include_router(reports.router, prefix="/reports", tags=["Reports"])

@app.on_event("startup")
async def startup_event():
    """Initialize services on startup."""
    logger.info("Starting up the Agentic Business Intelligence System.")
    # Initialize services if needed
    logger.info("Services initialized.")

@app.on_event("shutdown")
async def shutdown_event():
    """Clean up resources on shutdown."""
    logger.info("Shutting down the Agentic Business Intelligence System.")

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
    return {"message": "Welcome to the Agentic Business Intelligence API"}

@app.get("/health")
async def health_check():
    """Basic health check."""
    return {"status": "healthy"}

@app.get("/status")
async def system_status():
    """Get system status and metrics."""
    try:
        # In production, return actual metrics
        return {
            "status": "operational",
            "active_agents": 3,
            "queries_processed": 150,
            "insights_generated": 45
        }
    except Exception as e:
        logger.error(f"Error getting system status: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail="Failed to get system status")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8002)
