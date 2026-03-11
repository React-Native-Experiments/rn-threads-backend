from unittest.mock import AsyncMock, patch
from uuid import UUID, uuid4

import pytest
from httpx import ASGITransport, AsyncClient

from src.auth.dependencies import get_current_user_id
from src.main import app
from src.user.dependencies import get_user_service

MOCK_USER_ID = str(uuid4())


@pytest.fixture
def mock_user():
    """A fake user object that mimics a Tortoise User model instance."""
    user = AsyncMock()
    user.id = UUID(MOCK_USER_ID)
    user.username = "johndoe"
    user.email = "john@example.com"
    user.hashed_password = "hashed"
    user.first_name = "John"
    user.last_name = "Doe"
    user.location = None
    user.website_url = None
    user.bio = None
    user.avatar_url = None
    user.is_active = True
    return user


@pytest.fixture
def mock_service():
    return AsyncMock()


@pytest.fixture
async def client(mock_service):
    app.dependency_overrides[get_user_service] = lambda: mock_service
    app.dependency_overrides[get_current_user_id] = lambda: MOCK_USER_ID
    with patch("src.main.init_db", new=AsyncMock()), patch("src.main.close_db", new=AsyncMock()):
        async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as c:
            yield c
    app.dependency_overrides.clear()


@pytest.fixture
async def auth_client():
    with patch("src.main.init_db", new=AsyncMock()), patch("src.main.close_db", new=AsyncMock()):
        async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as c:
            yield c
