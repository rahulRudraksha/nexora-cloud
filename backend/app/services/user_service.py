
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.user import User
from app.core.security import hash_password, verify_password


# Raised when an email address is already registered.
class UserConflictError(Exception):
    pass


# Raised when login credentials are invalid or the account is inactive.
class AuthenticationError(Exception):
    pass


# Normalize email addresses before storing or searching for users.
def normalize_email(email: str) -> str:
    return email.strip().lower()


# Register a new global user account.
def create_user(
    db: Session,
    email: str,
    password: str,
    full_name: str
) -> User:

    normalized_email = normalize_email(email)

    # Check for an existing account before inserting a new user.
    existing_user = db.scalar(
        select(User).where(User.email == normalized_email)
    )

    if existing_user:
        raise UserConflictError("Email address is already registered")

    # Hash the password before it is stored in PostgreSQL.
    user = User(
        email=normalized_email,
        password_hash=hash_password(password),
        full_name=full_name.strip()
    )

    db.add(user)

    try:
        # Persist the new user account.
        db.commit()
        db.refresh(user)

    except IntegrityError as error:
        db.rollback()

        # Protect against duplicate registrations arriving concurrently.
        raise UserConflictError(
            "Email address is already registered"
        ) from error

    except Exception:
        db.rollback()
        raise

    return user


# Authenticate a user using their email address and password.
def authenticate_user(
    db: Session,
    email: str,
    password: str
) -> User:

    normalized_email = normalize_email(email)

    # Find the global user account using the normalized email.
    user = db.scalar(
        select(User).where(User.email == normalized_email)
    )

    # Return the same authentication error for unknown users and wrong passwords.
    if user is None:
        raise AuthenticationError("Invalid email or password")

    if not verify_password(password, user.password_hash):
        raise AuthenticationError("Invalid email or password")

    # Prevent deactivated accounts from authenticating.
    if not user.is_active:
        raise AuthenticationError("Account is inactive")

    return user
