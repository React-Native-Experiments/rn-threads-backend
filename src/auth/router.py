from fastapi import APIRouter, status

from src.user.schemas import UserCreate, UserResponse

from .schemas import LoginRequest, TokenResponse
from .service import AuthService

router = APIRouter(prefix="/auth", tags=["auth"])

_service = AuthService()


@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def register(data: UserCreate):
    return await _service.register(data)


@router.post("/login", response_model=TokenResponse)
async def login(data: LoginRequest):
    return await _service.login(data)
