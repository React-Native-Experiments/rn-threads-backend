from tortoise import fields
from tortoise.models import Model


class User(Model):
    # primary identifier
    id = fields.UUIDField(pk=True)

    # authentication / identity
    username = fields.CharField(max_length=50, unique=True)
    email = fields.CharField(max_length=255, unique=True)
    hashed_password = fields.CharField(max_length=255)

    # personal information
    first_name = fields.CharField(max_length=100, null=True)
    last_name = fields.CharField(max_length=100, null=True)

    # profile details
    location = fields.CharField(max_length=255, null=True)
    website_url = fields.CharField(max_length=255, null=True)
    bio = fields.TextField(null=True)
    avatar_url = fields.CharField(max_length=255, null=True)

    # account state
    is_active = fields.BooleanField(default=True)

    # audit fields
    created_at = fields.DatetimeField(auto_now_add=True)
    updated_at = fields.DatetimeField(auto_now=True)

    class Meta:
        table = "users"
