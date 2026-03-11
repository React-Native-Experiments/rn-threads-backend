from uuid import uuid4

import pytest

from src.common.exceptions import ConflictError, NotFoundError


@pytest.mark.asyncio
class TestListUsers:
    async def test_returns_empty_list(self, client, mock_service):
        mock_service.get_all.return_value = []
        response = await client.get("/users/")
        assert response.status_code == 200
        assert response.json() == []

    async def test_returns_users(self, client, mock_service, mock_user):
        mock_service.get_all.return_value = [mock_user]
        response = await client.get("/users/")
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 1
        assert data[0]["username"] == "johndoe"


@pytest.mark.asyncio
class TestGetUser:
    async def test_returns_user(self, client, mock_service, mock_user):
        mock_service.get_by_id.return_value = mock_user
        response = await client.get(f"/users/{mock_user.id}")
        assert response.status_code == 200
        assert response.json()["username"] == "johndoe"

    async def test_not_found(self, client, mock_service):
        user_id = uuid4()
        mock_service.get_by_id.side_effect = NotFoundError(f"User '{user_id}' not found")
        response = await client.get(f"/users/{user_id}")
        assert response.status_code == 404


@pytest.mark.asyncio
class TestCreateUser:
    async def test_creates_user(self, client, mock_service, mock_user):
        mock_service.create.return_value = mock_user
        payload = {
            "username": "johndoe",
            "email": "john@example.com",
            "password": "secret123",
        }
        response = await client.post("/users/", json=payload)
        assert response.status_code == 201
        assert response.json()["username"] == "johndoe"
        mock_service.create.assert_awaited_once()

    async def test_conflict_email(self, client, mock_service):
        mock_service.create.side_effect = ConflictError("User with email 'john@example.com' already exists")
        payload = {
            "username": "johndoe",
            "email": "john@example.com",
            "password": "secret123",
        }
        response = await client.post("/users/", json=payload)
        assert response.status_code == 409

    async def test_invalid_email(self, client):
        payload = {
            "username": "johndoe",
            "email": "not-an-email",
            "password": "secret123",
        }
        response = await client.post("/users/", json=payload)
        assert response.status_code == 422

    async def test_missing_required_fields(self, client):
        response = await client.post("/users/", json={})
        assert response.status_code == 422


@pytest.mark.asyncio
class TestUpdateUser:
    async def test_updates_user(self, client, mock_service, mock_user):
        mock_user.first_name = "Jane"
        mock_service.update.return_value = mock_user
        response = await client.patch(f"/users/{mock_user.id}", json={"first_name": "Jane"})
        assert response.status_code == 200
        assert response.json()["first_name"] == "Jane"
        mock_service.update.assert_awaited_once()

    async def test_not_found(self, client, mock_service):
        user_id = uuid4()
        mock_service.update.side_effect = NotFoundError(f"User '{user_id}' not found")
        response = await client.patch(f"/users/{user_id}", json={"first_name": "Jane"})
        assert response.status_code == 404


@pytest.mark.asyncio
class TestDeleteUser:
    async def test_deletes_user(self, client, mock_service, mock_user):
        mock_service.delete.return_value = None
        response = await client.delete(f"/users/{mock_user.id}")
        assert response.status_code == 204
        mock_service.delete.assert_awaited_once()

    async def test_not_found(self, client, mock_service):
        user_id = uuid4()
        mock_service.delete.side_effect = NotFoundError(f"User '{user_id}' not found")
        response = await client.delete(f"/users/{user_id}")
        assert response.status_code == 404
