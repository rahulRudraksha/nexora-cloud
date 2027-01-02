from app.core.security import (
    hash_password,
    verify_password,
    create_access_token,
    decode_access_token
)


# Verify that passwords are hashed and can be checked correctly.
def test_password_hashing():
    password = "TestPassword123!"

    hashed_password = hash_password(password)

    assert hashed_password != password
    assert verify_password(password, hashed_password)
    assert not verify_password("WrongPassword123!", hashed_password)


# Verify that JWT tokens contain the correct user identity.
def test_access_token_creation_and_decoding():
    user_id = "123"

    token = create_access_token(user_id)
    payload = decode_access_token(token)

    assert payload["sub"] == user_id
    assert "exp" in payload
    assert "iat" in payload