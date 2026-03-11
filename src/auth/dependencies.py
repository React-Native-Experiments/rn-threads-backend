from fastapi import Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jose import JWTError, jwt

from src.common.exceptions import UnauthorizedError
from src.config import settings

bearer_scheme = HTTPBearer()


def get_current_user_id(credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme)) -> str:
    """Extract and validate the user ID from a JWT Bearer token.

    Raises:
        UnauthorizedError: Token is invalid or expired.
    """
    try:
        payload = jwt.decode(credentials.credentials, settings.jwt_secret, algorithms=[settings.jwt_algorithm])
        user_id: str | None = payload.get("sub")

        if not user_id:
            raise UnauthorizedError("Invalid token")

        return user_id

    except JWTError:
        raise UnauthorizedError("Invalid or expired token")
