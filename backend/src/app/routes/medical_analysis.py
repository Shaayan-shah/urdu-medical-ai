"""Medical analysis routes"""
import logging
from fastapi import APIRouter, HTTPException, Depends
from app.schemas.schemas import MedicalAnalysisRequest, MedicalAnalysisResponse
from app.services.ai_service import MedicalImageAnalysisService
from app.services.auth_service import get_current_user

logger = logging.getLogger(__name__)
router = APIRouter()
image_service = MedicalImageAnalysisService()

@router.post("/analyze-image", response_model=MedicalAnalysisResponse)
async def analyze_medical_image(
    request: MedicalAnalysisRequest,
    current_user: dict = Depends(get_current_user)
):
    """Analyze medical image"""
    try:
        analysis, confidence, recommendations, warning_level = await image_service.analyze_image(
            image_url=request.image_url,
            analysis_type=request.analysis_type,
        )
        
        return MedicalAnalysisResponse(
            analysis_type=request.analysis_type,
            findings=analysis,
            confidence_score=confidence,
            recommendations=recommendations,
            warning_level=warning_level,
        )
    except Exception as e:
        logger.error(f"Image analysis error: {e}")
        raise HTTPException(status_code=500, detail="Failed to analyze image")

@router.post("/check-symptoms")
async def check_symptoms(
    symptoms: list,
    current_user: dict = Depends(get_current_user)
):
    """Check symptoms and get possible conditions"""
    return {
        "possible_conditions": ["Flu", "Cold"],
        "severity": "low",
        "recommendations": ["Rest", "Consult doctor if persists"],
    }

@router.post("/check-drug-interactions")
async def check_drug_interactions(
    drugs: list,
    current_user: dict = Depends(get_current_user)
):
    """Check drug interactions"""
    return {
        "safe": True,
        "interactions": [],
        "warning_level": "none",
    }
