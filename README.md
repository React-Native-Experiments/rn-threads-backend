# threads-backend

A simple Twitter/Threads-like backend built as a playground for learning FastAPI, Tortoise ORM, and JWT auth. Don't expect production quality — it's for experimentation.

## Stack

- Python 3.13
- FastAPI + Uvicorn
- Tortoise ORM + SQLite
- JWT (python-jose)
- Pydantic v2

## Getting started

```bash
uv sync
make run
```

API docs available at `http://localhost:8000/docs`

## Commands

| Command        | Description             |
|----------------|-------------------------|
| `make run`     | Start the dev server    |
| `make test`    | Run tests               |
| `make lint`    | Lint with ruff          |
| `make format`  | Format with ruff        |
| `make migrate` | Generate a migration    |
| `make upgrade` | Apply pending migrations|

## Routes

| Method | Path | Description | Auth |
|---|---|---|---|
| `POST` | `/auth/register` | Register new user | Public |
| `POST` | `/auth/login` | Login and get token | Public |
| `GET` | `/user` | List all users | Public |
| `GET` | `/user/{id}` | Get user profile | Public |
| `GET` | `/me` | Get current user | Bearer |
| `PATCH` | `/me` | Update current user | Bearer |
| `DELETE` | `/me` | Delete current user | Bearer |

## Architecture

See [architecture.md](architecture.md).
