from uuid import uuid4

import pytest

from src.common.exceptions import NotFoundError


@pytest.mark.asyncio
class TestListUsers:
    async def test_returns_empty_list(self, client, mock_service):
        mock_service.get_all.return_value = []
        response = await client.get("/user/")
        assert response.status_code == 200
        assert response.json() == []

    async def test_returns_users(self, client, mock_service, mock_user):
        mock_service.get_all.return_value = [mock_user]
        response = await client.get("/user/")
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 1
        assert data[0]["username"] == "johndoe"


@pytest.mark.asyncio
class TestGetUser:
    async def test_returns_user(self, client, mock_service, mock_user):
        mock_service.get_by_id.return_value = mock_user
        response = await client.get(f"/user/{mock_user.id}")
        assert response.status_code == 200
        assert response.json()["username"] == "johndoe"

    async def test_not_found(self, client, mock_service):
        user_id = uuid4()
        mock_service.get_by_id.side_effect = NotFoundError(f"User '{user_id}' not found")
        response = await client.get(f"/user/{user_id}")
        assert response.status_code == 404
