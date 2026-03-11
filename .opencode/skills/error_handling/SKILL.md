---
name: error-handling
description: Use this skill whenever writing, reviewing, or refactoring error handling in a FastAPI project. Triggers when the user asks to add error handling, create custom exceptions, handle errors in services or routes, set up exception handlers, or when creating new service methods that need to raise domain errors. Also use when the user mentions "error handling", "exceptions", "raise errors", "handle errors", "error responses", or is building any service/route that involves failure cases. This skill follows NestJS-inspired conventions adapted for FastAPI — domain exceptions carry HTTP semantics and a single global handler catches them all.
---

## Philosophy

Services raise, one global handler responds. Exceptions live in `common/exceptions.py`, carry an HTTP status code and a default message, and a single handler in `common/exception_handlers.py` translates them into JSON responses. This is the NestJS pattern adapted for FastAPI.

## Exception Hierarchy

All domain exceptions inherit from `AppError`. Each subclass sets a `status_code` and a default `detail`. Callers can override `detail` at raise time.

### Location

```
common/
├── exceptions.py
└── exception_handlers.py
```

### Base Class

```python
# common/exceptions.py

class AppError(Exception):
    status_code: int
    detail: str

    def __init__(self, detail: str | None = None):
        if type(self) is AppError:
            raise TypeError("Cannot instantiate AppError directly")
        message = detail or self.__class__.detail
        super().__init__(message)
        self.detail = message
```

`AppError` cannot be raised directly — only concrete subclasses. No ABC needed, the `__init__` guard handles it.

### Built-in Exceptions

These mirror standard HTTP error semantics. Always use these before creating new ones.

```python
class BadRequestError(AppError):
    status_code = 400
    detail = "Bad request"


class UnauthorizedError(AppError):
    status_code = 401
    detail = "Not authenticated"


class ForbiddenError(AppError):
    status_code = 403
    detail = "Not allowed"


class NotFoundError(AppError):
    status_code = 404
    detail = "Resource not found"


class ConflictError(AppError):
    status_code = 409
    detail = "Resource already exists"


class UnprocessableEntityError(AppError):
    status_code = 422
    detail = "Unprocessable entity"
```

### Adding New Exceptions

If none of the built-in exceptions fit, create a new subclass. Rules:

1. It must inherit from `AppError`.
2. It must define `status_code` and `detail` as class attributes.
3. Name it `<Noun>Error` (e.g., `RateLimitError`, `PaymentRequiredError`).
4. Place it in `common/exceptions.py` alongside the others.

```python
class RateLimitError(AppError):
    status_code = 429
    detail = "Too many requests"
```

Do NOT create feature-specific exception files. All exceptions live in `common/exceptions.py`. The detail message passed at raise time provides the feature context.

## Global Exception Handler

### Location

`common/exception_handlers.py`

### Implementation

```python
from fastapi import Request
from fastapi.responses import JSONResponse

from .exceptions import AppError


async def app_error_handler(request: Request, exc: AppError) -> JSONResponse:
    return JSONResponse(
        status_code=exc.status_code,
        content={"detail": exc.detail},
    )
```

### Registration

In `main.py`, register once:

```python
from common.exceptions import AppError
from common.exception_handlers import app_error_handler

app = FastAPI()
app.add_exception_handler(AppError, app_error_handler)
```

This catches `AppError` and all subclasses. No per-exception registration needed.

## Usage in Services

Services raise domain exceptions. They never import `HTTPException` or return HTTP responses.

```python
from common.exceptions import NotFoundError, ConflictError

class UserService:
    async def get_by_id(self, user_id: UUID) -> User:
        """Fetch a user by ID.

        Raises:
            NotFoundError: User does not exist.
        """
        try:
            return await User.get(id=user_id)
        except DoesNotExist:
            raise NotFoundError(f"User '{user_id}' not found")

    async def create(self, data: UserCreate) -> User:
        """Create a new user.

        Raises:
            ConflictError: Email or username already taken.
        """
        conflict = await User.filter(
            Q(email=data.email) | Q(username=data.username)
        ).first()

        if conflict:
            if conflict.email == data.email:
                raise ConflictError(f"User with email '{data.email}' already exists")
            raise ConflictError(f"User with username '{data.username}' already exists")

        # ...
```

### Detail Messages

Always pass a specific message when raising. The class-level `detail` is a fallback, not the norm.

```python
# Good — specific context
raise NotFoundError(f"User '{user_id}' not found")
raise ConflictError(f"User with email '{email}' already exists")

# Acceptable — when context is obvious
raise UnauthorizedError()
raise ForbiddenError()

# Bad — generic when you have context
raise NotFoundError()  # which resource? what ID?
```

## Usage in Routes

Routes do NOT catch domain exceptions. They let them bubble up to the global handler. Routes stay clean.

```python
@router.get("/users/{user_id}")
async def get_user(user_id: UUID, service: UserService = Depends(get_user_service)):
    return await service.get_by_id(user_id)
```

No try/except. The handler does the work.

### When Routes CAN Raise

Routes may raise domain exceptions directly for request-level validation that doesn't belong in a service:

```python
@router.post("/users/{user_id}/avatar")
async def upload_avatar(user_id: UUID, file: UploadFile):
    if file.content_type not in ("image/png", "image/jpeg"):
        raise BadRequestError("Avatar must be PNG or JPEG")
    # ...
```

## Rules Summary

1. All exceptions live in `common/exceptions.py`.
2. All exceptions inherit from `AppError`.
3. One global handler in `common/exception_handlers.py`, registered once in `main.py`.
4. Services raise domain exceptions, never `HTTPException`.
5. Routes don't catch domain exceptions — they bubble to the handler.
6. Pass specific detail messages when context is available.
7. Document raised exceptions in service docstrings under `Raises:`.