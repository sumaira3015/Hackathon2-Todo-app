from fastapi import APIRouter, Depends, HTTPException, status, Form
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlmodel import Session
from datetime import timedelta
from typing import Dict
from src.database import get_session
from src.models.user import UserCreate, UserPublic
from src.services.auth import authenticate_user, create_user, create_access_token, ACCESS_TOKEN_EXPIRE_MINUTES, get_current_user
from src.utils.logging import logger
from src.utils.errors import ServerError, ValidationError

security = HTTPBearer()

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/register", response_model=UserPublic)
async def register(user_create: UserCreate, session: Session = Depends(get_session)):
    try:
        user = create_user(session, user_create)
        logger.info(f"Registered new user with ID: {user.id}")
        return UserPublic(
            id=user.id,
            name=user.name,
            email=user.email,
            email_verified=user.email_verified,
            image=user.image,
            created_at=user.created_at
        )
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error registering user: {str(e)}", exc_info=True)
        raise ServerError("Failed to register user")

@router.post("/login")
async def login(email: str = Form(...), password: str = Form(...), session: Session = Depends(get_session)):
    try:
        user = authenticate_user(session, email, password)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect email or password",
                headers={"WWW-Authenticate": "Bearer"},
            )

        access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
        access_token = create_access_token(
            data={"sub": user.id}, expires_delta=access_token_expires
        )

        logger.info(f"User {user.id} logged in successfully")
        return {"access_token": access_token, "token_type": "bearer"}
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error during login: {str(e)}", exc_info=True)
        raise ServerError("Failed to login")

@router.get("/me", response_model=UserPublic)
async def get_current_user_profile(current_user = Depends(get_current_user)):
    return UserPublic(
        id=current_user.id,
        name=current_user.name,
        email=current_user.email,
        email_verified=current_user.email_verified,
        image=current_user.image,
        created_at=current_user.created_at
    )

@router.post("/logout")
async def logout(credentials: HTTPAuthorizationCredentials = Depends(security)):
    # In a real implementation, you might add the token to a blacklist
    # For now, we just return a success message
    return {"message": "Logged out successfully"}