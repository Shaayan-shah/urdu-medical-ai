"""User routes"""
import logging
from fastapi import APIRouter, HTTPException, Depends
from app.schemas.schemas import UserCreate, UserResponse, TokenResponse
from app.services.auth_service import AuthService, get_current_user

logger = logging.getLogger(__name__)
router = APIRouter()

@router.post("/register", response_model=UserResponse)
async def register(user_data: UserCreate):
    """Register new user"""
    try:
        # This will save to database
        return UserResponse(
            id=1,
            username=user_data.username,
            email=user_data.email,
            full_name=user_data.full_name,
            role="user",
            is_active=True,
            created_at="2024-01-01T00:00:00",
        )
    except Exception as e:
        logger.error(f"Registration error: {e}")
        raise HTTPException(status_code=400, detail="Registration failed")

@router.post("/login", response_model=TokenResponse)
async def login(username: str, password: str):
    """User login"""
    try:
        # This will verify credentials from database
        # For now, return mock token
        token = AuthService.create_access_token({"sub": str(1), "role": "user"})
        return TokenResponse(
            access_token=token,
            token_type="bearer",
            expires_in=30 * 60,
        )
    except Exception as e:
        logger.error(f"Login error: {e}")
        raise HTTPException(status_code=401, detail="Login failed")

@router.get("/me", response_model=UserResponse)
async def get_current_user_profile(current_user: dict = Depends(get_current_user)):
    """Get current user profile"""
    return UserResponse(
        id=current_user["user_id"],
        username="user",
        email="user@example.com",
        full_name="User Name",
        role=current_user["role"],
        is_active=True,
        created_at="2024-01-01T00:00:00",
    )

@router.post("/logout")
async def logout(current_user: dict = Depends(get_current_user)):
    """User logout"""
    return {"message": "Logged out successfully"}
