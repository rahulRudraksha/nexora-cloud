
# Test user registration and login API workflows.

def test_register_user(client):
    response = client.post(
        "/api/v1/auth/register",
        json={
            "email": "Alice@Example.com",
            "password": "SecurePassword123!",
            "full_name": "Alice Smith"
        }
    )

    assert response.status_code == 201

    data = response.json()

    assert data["email"] == "alice@example.com"
    assert data["full_name"] == "Alice Smith"
    assert data["is_active"] is True
    assert "password_hash" not in data
    assert "password" not in data


# Verify that email normalization prevents duplicate accounts.
def test_register_duplicate_email(client):
    payload = {
        "email": "alice@example.com",
        "password": "SecurePassword123!",
        "full_name": "Alice Smith"
    }

    first_response = client.post(
        "/api/v1/auth/register",
        json=payload
    )

    second_response = client.post(
        "/api/v1/auth/register",
        json={
            **payload,
            "email": " ALICE@EXAMPLE.COM "
        }
    )

    assert first_response.status_code == 201
    assert second_response.status_code == 409


# Verify that valid credentials produce a JWT access token.
def test_login_user(client):
    client.post(
        "/api/v1/auth/register",
        json={
            "email": "alice@example.com",
            "password": "SecurePassword123!",
            "full_name": "Alice Smith"
        }
    )

    response = client.post(
        "/api/v1/auth/login",
        json={
            "email": "ALICE@example.com",
            "password": "SecurePassword123!"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["token_type"] == "bearer"
    assert "access_token" in data
    assert len(data["access_token"]) > 0


# Verify that incorrect credentials are rejected.
def test_login_with_wrong_password(client):
    client.post(
        "/api/v1/auth/register",
        json={
            "email": "alice@example.com",
            "password": "SecurePassword123!",
            "full_name": "Alice Smith"
        }
    )

    response = client.post(
        "/api/v1/auth/login",
        json={
            "email": "alice@example.com",
            "password": "WrongPassword123!"
        }
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid email or password"


# Verify that unknown email addresses receive the same authentication error.
def test_login_with_unknown_email(client):
    response = client.post(
        "/api/v1/auth/login",
        json={
            "email": "unknown@example.com",
            "password": "SecurePassword123!"
        }
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid email or password"


# Verify that short passwords are rejected by request validation.
def test_register_with_short_password(client):
    response = client.post(
        "/api/v1/auth/register",
        json={
            "email": "alice@example.com",
            "password": "short",
            "full_name": "Alice Smith"
        }
    )

    assert response.status_code == 422


# Verify that a valid JWT can access the protected profile endpoint.
def test_get_current_user(client):
    client.post(
        "/api/v1/auth/register",
        json={
            "email": "alice@example.com",
            "password": "SecurePassword123!",
            "full_name": "Alice Smith"
        }
    )

    login_response = client.post(
        "/api/v1/auth/login",
        json={
            "email": "alice@example.com",
            "password": "SecurePassword123!"
        }
    )

    token = login_response.json()["access_token"]

    response = client.get(
        "/api/v1/auth/me",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200
    assert response.json()["email"] == "alice@example.com"


# Verify that protected endpoints reject requests without a token.
def test_get_current_user_without_token(client):
    response = client.get("/api/v1/auth/me")

    assert response.status_code == 401


# Verify that protected endpoints reject invalid JWTs.
def test_get_current_user_with_invalid_token(client):
    response = client.get(
        "/api/v1/auth/me",
        headers={"Authorization": "Bearer invalid-token"}
    )

    assert response.status_code == 401