
from fastapi import FastAPI

from app.core.config import settings
from app.api.routes import auth, health, tenants


# Initialize the FastAPI application.
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="AI-powered enterprise support automation platform"
)

# Register user authentication endpoints.
app.include_router(
    auth.router,
    prefix=f"{settings.API_PREFIX}/auth",
    tags=["Authentication"]
)

# Register application API routes.
app.include_router(
    health.router,
    prefix=settings.API_PREFIX
)

# Register application API routes.
app.include_router(
    health.router,
    prefix=settings.API_PREFIX
)

app.include_router(
    tenants.router,
    prefix=f"{settings.API_PREFIX}/tenants"
)


# Root endpoint to identify the application.
@app.get("/", tags=["Root"])
async def root():
    return {
        "message": "Welcome to Nexora Cloud",
        "version": settings.APP_VERSION
    }
