
import os

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.core.database import Base, get_db
from app.main import app
from app import models as app_models
from pathlib import Path
from dotenv import load_dotenv


# Read the dedicated test database URL.
load_dotenv()
TEST_DATABASE_URL = os.environ["TEST_DATABASE_URL"]

# Load environment variables from the backend directory.
BACKEND_DIR = Path(__file__).resolve().parents[1]
load_dotenv(BACKEND_DIR / ".env")


# Create a separate SQLAlchemy engine for automated tests.
test_engine = create_engine(
    TEST_DATABASE_URL,
    pool_pre_ping=True
)


# Create a session factory connected to the test database.
TestingSessionLocal = sessionmaker(
    bind=test_engine,
    autoflush=False,
    autocommit=False
)


# Provide a clean database and API client for each test.
@pytest.fixture
def client():

    # Create all registered model tables in the test database.
    Base.metadata.create_all(bind=test_engine)

    # Override the application's database dependency.
    def override_get_db():
        db = TestingSessionLocal()

        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db

    # Create a test client for making API requests.
    with TestClient(app) as test_client:
        yield test_client

    # Remove the dependency override after the test.
    app.dependency_overrides.clear()

    # Clean up test tables without touching development data.
    Base.metadata.drop_all(bind=test_engine)
