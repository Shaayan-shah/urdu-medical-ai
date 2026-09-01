"""Health check routes"""
import logging
from fastapi import APIRouter
from app.schemas.schemas import HealthResponse

logger = logging.getLogger(__name__)
router = APIRouter()

@router.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint"""
    return HealthResponse(
        status="healthy",
        version="1.0.0",
        database="connected",
        cache="connected",
    )

@router.get("/version")
async def get_version():
    """Get API version"""
    return {"version": "1.0.0", "name": "Urdu Medical AI"}
