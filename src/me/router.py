from uuid import UUID

from fastapi import APIRouter, Depends, status

from src.auth.dependencies import get_current_user_id
from src.user.dependencies import get_user_service
from src.user.schemas import UserResponse, UserUpdate
from src.user.service import UserService

router = APIRouter(prefix="/me", tags=["me"], dependencies=[Depends(get_current_user_id)])


@router.get("/", response_model=UserResponse)
async def get_me(
    current_user_id: str = Depends(get_current_user_id),
    service: UserService = Depends(get_user_service),
):
    return await service.get_by_id(UUID(current_user_id))


@router.patch("/", response_model=UserResponse)
async def update_me(
    data: UserUpdate,
    current_user_id: str = Depends(get_current_user_id),
    service: UserService = Depends(get_user_service),
):
    return await service.update(UUID(current_user_id), data)


@router.delete("/", status_code=status.HTTP_204_NO_CONTENT)
async def delete_me(
    current_user_id: str = Depends(get_current_user_id),
    service: UserService = Depends(get_user_service),
):
    await service.delete(UUID(current_user_id))
