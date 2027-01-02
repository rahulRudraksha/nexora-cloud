
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.dependencies import get_current_user
from app.models.user import User

from app.core.database import get_db
from app.core.security import create_access_token
from app.schemas.user import (
    UserCreate,
    UserLogin,
    UserResponse,
    TokenResponse
)
from app.services.user_service import (
    create_user,
    authenticate_user,
    UserConflictError,
    AuthenticationError
)


router = APIRouter()


# Register a new global user account.
@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED
)
def register_user(
    user_data: UserCreate,
    db: Session = Depends(get_db)
):
    try:
        # Create the user through the service layer.
        user = create_user(
            db=db,
            email=str(user_data.email),
            password=user_data.password,
            full_name=user_data.full_name
        )

        return user

    except UserConflictError as error:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(error)
        )


# Authenticate a user and issue a JWT access token.
@router.post(
    "/login",
    response_model=TokenResponse
)
def login_user(
    credentials: UserLogin,
    db: Session = Depends(get_db)
):
    try:
        # Verify the supplied email and password.
        user = authenticate_user(
            db=db,
            email=str(credentials.email),
            password=credentials.password
        )

        # Issue a token containing the authenticated user's ID.
        access_token = create_access_token(
            subject=str(user.id)
        )

        return {
            "access_token": access_token,
            "token_type": "bearer"
        }

    except AuthenticationError:
        # Do not reveal whether an email exists or a password was incorrect.
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
            headers={"WWW-Authenticate": "Bearer"}
        )
# Return the identity of the currently authenticated user.
@router.get("/me", response_model=UserResponse)
def get_my_profile(
    current_user: User = Depends(get_current_user)
):
    return current_user