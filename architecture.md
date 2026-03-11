# Architecture: Feature-Based FastAPI

This project follows a **feature-based architecture**, inspired by NestJS. Instead of grouping files by type (e.g., `controllers/`, `models/`), we group them by **domain feature** (e.g., `users/`, `threads/`). This keeps related logic co-located and makes the codebase scalable and maintainable.

## Directory Structure

```
threads-backend/
├── src/
│   ├── main.py                 # Application entry point (FastAPI app init)
│   ├── config.py               # Global configuration (env vars)
│   ├── database.py             # Database connection & session management
│   ├── common/                 # Shared utilities, exceptions, middleware
│   │   ├── exceptions.py
│   │   ├── dependencies.py
│   │   └── utils.py
│   │
│   ├── users/                  # [Feature] User Management
│   │   ├── router.py           # API Routes (Controllers)
│   │   ├── service.py          # Business Logic
│   │   ├── schemas.py          # Pydantic Models (DTOs)
│   │   ├── models.py           # Database Models (SQLAlchemy/Tortoise/etc)
│   │   └── dependencies.py     # Feature-specific dependencies
│   │
│   ├── threads/                # [Feature] Threads/Posts
│   │   ├── router.py
│   │   ├── service.py
│   │   ├── schemas.py
│   │   └── models.py
│   │
│   └── ... (other features)
│
├── tests/                      # Tests mirroring src structure
│   ├── users/
│   ├── threads/
│   └── conftest.py
│
├── pyproject.toml              # Dependencies & Tool Config
├── uv.lock                     # Dependency Lockfile
└── Makefile                    # Task runner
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
