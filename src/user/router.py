from uuid import UUID

from fastapi import APIRouter, Depends

from .dependencies import get_user_service
from .schemas import UserResponse
from .service import UserService

router = APIRouter(prefix="/user", tags=["user"])


@router.get("/", response_model=list[UserResponse])
async def list_users(service: UserService = Depends(get_user_service)):
    return await service.get_all()


@router.get("/{user_id}", response_model=UserResponse)
async def get_user(user_id: UUID, service: UserService = Depends(get_user_service)):
    return await service.get_by_id(user_id)
