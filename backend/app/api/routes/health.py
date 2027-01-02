from fastapi import APIRouter, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.core.database import get_db


router = APIRouter()


# Check whether the FastAPI application is running.
@router.get("/health", tags=["Health"])
async def health_check():

    return {
        "status": "healthy",
        "application": "Nexora Cloud"
    }


# Check whether the application can communicate with PostgreSQL.
@router.get("/health/database", tags=["Health"])
def database_health_check(db: Session = Depends(get_db)):

    try:
        # Execute a lightweight query against PostgreSQL.
        db.execute(text("SELECT 1"))

        return {
            "status": "healthy",
            "database": "connected"
        }

    except Exception:
        # Return an unhealthy status without exposing database details.
        return {
            "status": "unhealthy",
            "database": "disconnected"
        }