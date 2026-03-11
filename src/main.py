from contextlib import asynccontextmanager

from fastapi import FastAPI

from src.common.exception_handler import app_error_handler
from src.common.exceptions import AppError
from src.database import close_db, init_db
from src.users.router import router as users_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    yield
    await close_db()


app = FastAPI(lifespan=lifespan)

app.add_exception_handler(AppError, app_error_handler)

app.include_router(users_router)
