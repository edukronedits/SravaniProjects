"""
Main FastAPI application for AI-Powered Banking FAQ Chatbot.

This module initializes the FastAPI app, includes routers, and handles startup/shutdown events.
It provides a RESTful API for banking FAQ interactions using generative AI.
"""

import logging
from fastapi import FastAPI, Request, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from app.routes import chat, health, auth
from app.utils.logger import logger
from app.utils.config import settings

app = FastAPI(
    title="AI-Powered Banking FAQ Chatbot",
    version="1.0.0",
    description="Provides an interactive FAQ chatbot over banking knowledge using generative AI.",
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
app.include_router(health.router, tags=["Health"])
app.include_router(auth.router, prefix="/auth", tags=["Authentication"])
app.include_router(chat.router, prefix="/chat", tags=["Chat"])

@app.on_event("startup")
async def startup_event():
    """Initialize services on startup."""
    logger.info("Starting up the Banking FAQ Chatbot application.")
    # Initialize LLM service if needed
    app.state.llm_service = chat.LLM_SERVICE
    logger.info("LLM service initialized.")

@app.on_event("shutdown")
async def shutdown_event():
    """Clean up resources on shutdown."""
    logger.info("Shutting down the Banking FAQ Chatbot application.")
    if hasattr(app.state, 'llm_service'):
        await app.state.llm_service.close()
        logger.info("LLM service closed.")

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
    return {"message": "Welcome to the Banking FAQ Chatbot API"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
