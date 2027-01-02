
from datetime import datetime, timedelta, timezone

import jwt
from pwdlib import PasswordHash

from app.core.config import settings


# Initialize the recommended password hashing configuration (Argon2id).
password_hasher = PasswordHash.recommended()


# Convert a plaintext password into a secure Argon2id hash.
def hash_password(password: str) -> str:
    return password_hasher.hash(password)


# Verify a submitted password against its stored hash.
def verify_password(plain_password: str, hashed_password: str) -> bool:
    return password_hasher.verify(plain_password, hashed_password)


# Generate a signed JWT access token for an authenticated user.
def create_access_token(
    subject: str,
    expires_delta: timedelta | None = None
) -> str:

    # Calculate the token expiration time using UTC.
    now = datetime.now(timezone.utc)
    expires_at = now + (
        expires_delta
        if expires_delta is not None
        else timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    )

    # Store the user's ID and token timestamps in the JWT payload.
    payload = {
        "sub": subject,
        "iat": now,
        "exp": expires_at
    }

    # Sign the token using the configured secret and algorithm.
    return jwt.encode(
        payload,
        settings.JWT_SECRET_KEY,
        algorithm=settings.JWT_ALGORITHM
    )


# Decode and validate a JWT access token.
def decode_access_token(token: str) -> dict:

    # PyJWT validates the signature and expiration automatically.
    return jwt.decode(
        token,
        settings.JWT_SECRET_KEY,
        algorithms=[settings.JWT_ALGORITHM],
        options={"require": ["exp", "sub"]}
    )
