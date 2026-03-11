from unittest.mock import AsyncMock, patch
from uuid import uuid4

import pytest

from src.common.exceptions import ConflictError, UnauthorizedError
from src.user.schemas import UserResponse

REGISTER_PAYLOAD = {
    "username": "johndoe",
    "email": "john@example.com",
    "password": "secret123",
}

LOGIN_PAYLOAD = {
    "email": "john@example.com",
    "password": "secret123",
}


def make_user_response(**kwargs):
    defaults = {
        "id": uuid4(),
        "username": "johndoe",
        "email": "john@example.com",
        "first_name": "John",
        "last_name": "Doe",
        "location": None,
        "website_url": None,
        "bio": None,
        "avatar_url": None,
        "is_active": True,
    }
    return UserResponse(**{**defaults, **kwargs})


@pytest.mark.asyncio
class TestRegister:
    async def test_register_success(self, auth_client):
        user = make_user_response()
        with patch("src.auth.router._service.register", new=AsyncMock(return_value=user)):
            response = await auth_client.post("/auth/register", json=REGISTER_PAYLOAD)
        assert response.status_code == 201
        assert response.json()["username"] == "johndoe"
        assert response.json()["email"] == "john@example.com"

    async def test_register_conflict(self, auth_client):
        with patch(
            "src.auth.router._service.register",
            new=AsyncMock(side_effect=ConflictError("User with email 'john@example.com' already exists")),
        ):
            response = await auth_client.post("/auth/register", json=REGISTER_PAYLOAD)
        assert response.status_code == 409

    async def test_register_invalid_email(self, auth_client):
        payload = {**REGISTER_PAYLOAD, "email": "not-an-email"}
        response = await auth_client.post("/auth/register", json=payload)
        assert response.status_code == 422

    async def test_register_missing_fields(self, auth_client):
        response = await auth_client.post("/auth/register", json={})
        assert response.status_code == 422


@pytest.mark.asyncio
class TestLogin:
    async def test_login_success(self, auth_client):
        from src.auth.schemas import TokenResponse

        token = TokenResponse(access_token="mocked.jwt.token")
        with patch("src.auth.router._service.login", new=AsyncMock(return_value=token)):
            response = await auth_client.post("/auth/login", json=LOGIN_PAYLOAD)
        assert response.status_code == 200
        data = response.json()
        assert data["access_token"] == "mocked.jwt.token"
        assert data["token_type"] == "bearer"

    async def test_login_invalid_credentials(self, auth_client):
        with patch(
            "src.auth.router._service.login",
            new=AsyncMock(side_effect=UnauthorizedError("Invalid email or password")),
        ):
            response = await auth_client.post("/auth/login", json=LOGIN_PAYLOAD)
        assert response.status_code == 401

    async def test_login_missing_fields(self, auth_client):
        response = await auth_client.post("/auth/login", json={})
        assert response.status_code == 422
