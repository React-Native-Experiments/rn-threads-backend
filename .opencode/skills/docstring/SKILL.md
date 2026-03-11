---
name: service-docstrings
description: Use this skill when writing or documenting Python methods/functions, especially in FastAPI or similar frameworks. Triggers when the user asks to document, add docstrings, or when creating new methods/functions that need documentation. Also use when the user mentions "document my code", "add docstrings", "docs", or is reviewing service layer code and wants consistent documentation. This skill defines a minimal, exception-focused docstring convention for service methods.
---


## Services 

### Convention

Service method docstrings follow a minimal style: one line describing what the method does, then a `Raises` section listing domain exceptions. Skip documenting parameters when the type hints already tell the story.

### Format

```python
async def method_name(self, typed_param: Type) -> ReturnType:
    """One-line description of what this method does.

    Raises:
        ExceptionClass: When this exception is raised.
    """
```

### Rules

1. **One-line summary**: Present tense, concise. Describes the action, not the implementation.
2. **Skip `Args`/`Parameters`**: If the type hints are clear (`user_id: UUID`, `data: UserCreate`), don't repeat them in prose. Only document a parameter if its purpose is ambiguous from the name and type alone.
3. **Skip `Returns`**: The return type annotation is sufficient. Only document if the return value has non-obvious semantics (e.g., returns `None` on soft-delete vs hard-delete).
4. **Always document `Raises`**: List every domain exception the method can raise. This is the primary value of the docstring — callers need to know what to catch.
5. **No docstring for trivial methods**: If a method raises nothing and its name says it all (e.g., `get_all`), a docstring is optional.
6. **Private helpers don't need docstrings**: Methods like `_get_by_id` or `_check_conflict` are internal — document them only if the logic is non-obvious.

### Example

```python
class UserService:
    async def get_all(self) -> list[User]:
        return await User.all()

    async def get_by_id(self, user_id: UUID) -> User:
        """Fetch a user by ID.

        Raises:
            NotFoundError: User does not exist.
        """

    async def get_by_email(self, email: str) -> User:
        """Fetch a user by email.

        Raises:
            NotFoundError: User with given email does not exist.
        """

    async def create(self, data: UserCreate) -> User:
        """Create a new user.

        Raises:
            ConflictError: Email or username already taken.
        """

    async def update(self, user_id: UUID, data: UserUpdate) -> User:
        """Update a user's fields. Only fields present in data are modified.

        Raises:
            NotFoundError: User does not exist.
        """

    async def delete(self, user_id: UUID) -> None:
        """Delete a user.

        Raises:
            NotFoundError: User does not exist.
        """
```