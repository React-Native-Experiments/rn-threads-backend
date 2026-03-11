from datetime import datetime, timedelta, timezone

from jose import jwt

from src.common.exceptions import UnauthorizedError
from src.config import settings
from src.user.models import User
from src.user.schemas import UserCreate, UserResponse
from src.user.service import UserService, _verify_password

from .schemas import LoginRequest, TokenResponse


class AuthService:
    async def register(self, data: UserCreate) -> UserResponse:
        """Register a new user.

        Raises:
            ConflictError: Email or username already taken.
        """
        user = await UserService().create(data)
        return UserResponse.model_validate(user)

    async def login(self, data: LoginRequest) -> TokenResponse:
        """Authenticate a user and return a JWT access token.

        Raises:
            UnauthorizedError: Invalid email or password.
        """
        user = await User.get_or_none(email=data.email)

        if not user or not _verify_password(data.password, user.hashed_password):
            raise UnauthorizedError("Invalid email or password")

        token = self._create_access_token(str(user.id))
        return TokenResponse(access_token=token)

    def _create_access_token(self, subject: str) -> str:
        expire = datetime.now(timezone.utc) + timedelta(minutes=settings.jwt_expire_minutes)
        payload = {"sub": subject, "exp": expire}
        return jwt.encode(payload, settings.jwt_secret, algorithm=settings.jwt_algorithm)
