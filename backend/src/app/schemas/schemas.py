"""Pydantic schemas for API requests/responses"""
from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, EmailStr

class UserBase(BaseModel):
    """Base user schema"""
    username: str
    email: EmailStr
    full_name: str

class UserCreate(UserBase):
    """User creation schema"""
    password: str

class UserResponse(UserBase):
    """User response schema"""
    id: int
    role: str
    is_active: bool
    created_at: datetime
    
    class Config:
        from_attributes = True

class MessageCreate(BaseModel):
    """Message creation schema"""
    content: str
    image_url: Optional[str] = None

class MessageResponse(BaseModel):
    """Message response schema"""
    id: int
    role: str
    content: str
    confidence_score: Optional[float]
    created_at: datetime
    
    class Config:
        from_attributes = True

class ConversationCreate(BaseModel):
    """Conversation creation schema"""
    title: Optional[str] = None

class ConversationResponse(BaseModel):
    """Conversation response schema"""
    id: int
    title: Optional[str]
    summary: Optional[str]
    created_at: datetime
    messages: List[MessageResponse] = []
    
    class Config:
        from_attributes = True

class ChatRequest(BaseModel):
    """Chat request schema"""
    message: str
    conversation_id: Optional[int] = None
    image_url: Optional[str] = None
    language: str = "urdu"

class ChatResponse(BaseModel):
    """Chat response schema"""
    conversation_id: int
    message_id: int
    response: str
    confidence_score: float
    sources: List[str]
    suggestions: List[str] = []

class MedicalAnalysisRequest(BaseModel):
    """Medical analysis request"""
    image_url: str
    analysis_type: str  # dermatology, ophthalmology, general

class MedicalAnalysisResponse(BaseModel):
    """Medical analysis response"""
    analysis_type: str
    findings: str
    confidence_score: float
    recommendations: List[str]
    warning_level: str  # low, medium, high, critical

class TokenResponse(BaseModel):
    """Token response"""
    access_token: str
    token_type: str = "bearer"
    expires_in: int

class HealthResponse(BaseModel):
    """Health check response"""
    status: str
    version: str
    database: str
    cache: str
