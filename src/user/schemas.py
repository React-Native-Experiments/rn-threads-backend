from typing import Optional
from uuid import UUID

from pydantic import BaseModel, EmailStr


class UserBase(BaseModel):
    username: str
    email: EmailStr

    first_name: Optional[str] = None
    last_name: Optional[str] = None

    location: Optional[str] = None
    website_url: Optional[str] = None

    bio: Optional[str] = None
    avatar_url: Optional[str] = None


class UserCreate(UserBase):
    password: str


class UserUpdate(UserBase):
    username: Optional[str] = None
    email: Optional[EmailStr] = None
    password: Optional[str] = None

    is_active: Optional[bool] = None


class UserResponse(UserBase):
    id: UUID
    is_active: bool

    model_config = {"from_attributes": True}
