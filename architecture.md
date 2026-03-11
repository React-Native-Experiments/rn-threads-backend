# Architecture: Feature-Based FastAPI

This project follows a **feature-based architecture**, inspired by NestJS. Instead of grouping files by type (e.g., `controllers/`, `models/`), we group them by **domain feature** (e.g., `users/`, `threads/`). This keeps related logic co-located and makes the codebase scalable and maintainable.

## Directory Structure

```
threads-backend/
├── src/
│   ├── main.py                 # Application entry point (FastAPI app initialization)
│   ├── config.py               # Global configuration (environment variables)
│   ├── database.py             # Database initialization (Tortoise setup)
│
│   ├── common/                 # Shared cross-feature utilities
│   │   ├── exceptions.py
│   │   ├── dependencies.py
│   │   └── utils.py
│   │
│   ├── users/                  # [Feature] User Management
│   │   ├── router.py           # HTTP routes (API layer)
│   │   ├── service.py          # Business logic
│   │   ├── schemas.py          # Pydantic request/response models
│   │   ├── models.py           # Database models (Tortoise ORM)
│   │   └── dependencies.py     # Feature-specific dependencies
│   │
│   ├── threads/                # [Feature] Threads / Posts
│   │   ├── router.py
│   │   ├── service.py
│   │   ├── schemas.py
│   │   └── models.py
│   │
│   └── ... (other features)
│
├── tests/                      # Tests mirror the src structure
│   ├── users/
│   ├── threads/
│   └── conftest.py
│
├── pyproject.toml              # Dependencies and tool configuration
├── uv.lock                     # Dependency lockfile
└── Makefile                    # Project tasks
```

## Core Principles

1.  **Feature Modules**: Each folder in `src/` (except `common`) represents a self-contained feature. It should export its router to be included in the main application.
2.  **Service Layer Pattern**:
    *   **Routers (`router.py`)**: Handle HTTP requests, validate input (Schemas), and call Services. They *do not* contain business logic.
    *   **Services (`service.py`)**: Contain the core business logic. They interact with the Database or other services.
    *   **Schemas (`schemas.py`)**: Pydantic models for request validation and response serialization.
    *   **Models (`models.py`)**: Database entities.
3.  **Dependency Injection**: Use FastAPI's `Depends` for injecting services, database sessions, and configuration into routers.
4.  **Centralized Configuration**: All environment variables and config settings reside in `config.py`.

## Notes

Active Record models already contain query and persistence methods such as:

Repositories are typically useful when using **Data Mapper ORMs** such as SQLAlchemy.

However, this project uses **Tortoise ORM**, which follows the **Active Record pattern**.

Active Record models already contain query and persistence methods such as:

```
User.get(...)
User.filter(...)
User.create(...)
```

Adding repositories on top of this usually results in unnecessary wrapper functions.