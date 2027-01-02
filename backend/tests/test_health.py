from fastapi.testclient import TestClient


# Create a test client using the database fixture from conftest.py.
def test_health_check(client: TestClient):
    response = client.get("/api/v1/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "healthy",
        "application": "Nexora Cloud"
    }


# Verify that the root endpoint returns application information.
def test_root_endpoint(client: TestClient):
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["message"] == "Welcome to Nexora Cloud"


# Verify that the database health endpoint connects successfully.
def test_database_health_check(client: TestClient):
    response = client.get("/api/v1/health/database")

    assert response.status_code == 200
    assert response.json() == {
        "status": "healthy",
        "database": "connected"
    }