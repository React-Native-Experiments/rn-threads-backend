from uuid import UUID

import bcrypt
from tortoise.exceptions import DoesNotExist
from tortoise.expressions import Q

from src.common.exceptions import ConflictError, NotFoundError

from .models import User
from .schemas import UserCreate, UserUpdate


def _hash_password(password: str) -> str:
    return bcrypt.hashpw(password.encode()[:72], bcrypt.gensalt()).decode()


def _verify_password(password: str, hashed: str) -> bool:
    return bcrypt.checkpw(password.encode()[:72], hashed.encode())


class UserService:
    async def get_all(self) -> list[User]:
        return await User.all()

    async def get_by_id(self, user_id: UUID) -> User:
        """Fetch a user by ID.

        Raises:
            NotFoundError: User does not exist.
        """
        return await self._get_by_id(user_id)

    async def get_by_email(self, email: str) -> User:
        """Fetch a user by email.

        Raises:
            NotFoundError: User with given email does not exist.
        """
        try:
            return await User.get(email=email)
        except DoesNotExist:
            raise NotFoundError(f"User with email '{email}' not found")

    async def create(self, data: UserCreate) -> User:
        """Create a new user.

        Raises:
            ConflictError: Email or username already taken.
        """
        await self._check_conflict(data.username, data.email)

        user_data = data.model_dump(exclude={"password"})
        user_data["hashed_password"] = _hash_password(data.password)

        return await User.create(**user_data)

    async def update(self, user_id: UUID, data: UserUpdate) -> User:
        """Update a user's fields. Only fields present in data are modified.

        Raises:
            NotFoundError: User does not exist.
        """
        user = await self._get_by_id(user_id)
        update_data = data.model_dump(exclude_unset=True)

        if "password" in update_data:
            update_data["hashed_password"] = _hash_password(update_data.pop("password"))

        await user.update_from_dict(update_data).save()
        return user

    async def delete(self, user_id: UUID) -> None:
        """Delete a user.

        Raises:
            NotFoundError: User does not exist.
        """
        user = await self._get_by_id(user_id)
        await user.delete()

    async def _get_by_id(self, user_id: UUID) -> User:
        try:
            return await User.get(id=user_id)
        except DoesNotExist:
            raise NotFoundError(f"User '{user_id}' not found")

    async def _check_conflict(self, username: str, email: str) -> None:
        conflict = await User.filter(Q(email=email) | Q(username=username)).first()

        if conflict:
            if conflict.email == email:
                raise ConflictError(f"User with email '{email}' already exists")

            raise ConflictError(f"User with username '{username}' already exists")
