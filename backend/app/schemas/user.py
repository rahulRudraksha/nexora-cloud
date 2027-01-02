from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field


# Defines the data required to register a new user.
class UserCreate(BaseModel):
    email: EmailStr
    password: str = Field(min_length=12, max_length=128)
    full_name: str = Field(min_length=2, max_length=150)


# Defines the public user information returned by the API.
class UserResponse(BaseModel):
    id: int
    email: str
    full_name: str
    is_active: bool
    email_verified: bool
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


# Defines the credentials submitted during login.
class UserLogin(BaseModel):
    email: EmailStr
    password: str = Field(min_length=1, max_length=128)


# Defines the JWT response returned after successful login.
class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"