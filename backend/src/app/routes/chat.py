"""Chat routes"""
import logging
from typing import Optional
from fastapi import APIRouter, HTTPException, Depends
from app.schemas.schemas import ChatRequest, ChatResponse, ConversationResponse
from app.services.ai_service import MedicalAIChatService
from app.services.auth_service import get_current_user

logger = logging.getLogger(__name__)
router = APIRouter()
ai_service = MedicalAIChatService()

@router.post("/message", response_model=ChatResponse)
async def chat_message(
    request: ChatRequest,
    current_user: dict = Depends(get_current_user)
):
    """Send message and get AI response"""
    try:
        # Generate medical response
        response, confidence, sources = await ai_service.generate_medical_response(
            user_message=request.message,
            conversation_history=[],
            language=request.language,
        )
        
        return ChatResponse(
            conversation_id=request.conversation_id or 1,
            message_id=1,
            response=response,
            confidence_score=confidence,
            sources=sources,
            suggestions=["Consult doctor", "More details needed"],
        )
    except Exception as e:
        logger.error(f"Chat error: {e}")
        raise HTTPException(status_code=500, detail="Failed to process message")

@router.get("/conversations", response_model=list)
async def get_conversations(current_user: dict = Depends(get_current_user)):
    """Get user conversations"""
    # This will fetch from database
    return []

@router.post("/conversations", response_model=ConversationResponse)
async def create_conversation(current_user: dict = Depends(get_current_user)):
    """Create new conversation"""
    return ConversationResponse(
        id=1,
        title="New Conversation",
        created_at="2024-01-01T00:00:00",
    )
