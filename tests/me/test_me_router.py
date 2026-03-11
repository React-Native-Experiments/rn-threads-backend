import pytest

from src.common.exceptions import NotFoundError


@pytest.mark.asyncio
class TestGetMe:
    async def test_returns_current_user(self, client, mock_service, mock_user):
        mock_service.get_by_id.return_value = mock_user
        response = await client.get("/me/")
        assert response.status_code == 200
        assert response.json()["username"] == "johndoe"
        mock_service.get_by_id.assert_awaited_once()

    async def test_not_found(self, client, mock_service):
        mock_service.get_by_id.side_effect = NotFoundError("User not found")
        response = await client.get("/me/")
        assert response.status_code == 404


@pytest.mark.asyncio
class TestUpdateMe:
    async def test_updates_current_user(self, client, mock_service, mock_user):
        mock_user.first_name = "Jane"
        mock_service.update.return_value = mock_user
        response = await client.patch("/me/", json={"first_name": "Jane"})
        assert response.status_code == 200
        assert response.json()["first_name"] == "Jane"
        mock_service.update.assert_awaited_once()

    async def test_not_found(self, client, mock_service):
        mock_service.update.side_effect = NotFoundError("User not found")
        response = await client.patch("/me/", json={"first_name": "Jane"})
        assert response.status_code == 404


@pytest.mark.asyncio
class TestDeleteMe:
    async def test_deletes_current_user(self, client, mock_service):
        mock_service.delete.return_value = None
        response = await client.delete("/me/")
        assert response.status_code == 204
        mock_service.delete.assert_awaited_once()

    async def test_not_found(self, client, mock_service):
        mock_service.delete.side_effect = NotFoundError("User not found")
        response = await client.delete("/me/")
        assert response.status_code == 404
