from contextlib import asynccontextmanager

from fastapi import FastAPI

from src.auth.router import router as auth_router
from src.common.exception_handler import app_error_handler
from src.common.exceptions import AppError
from src.common.openapi import with_error_response_schema
from src.database import close_db, init_db
from src.me.router import router as me_router
from src.user.router import router as user_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    yield
    await close_db()


app = FastAPI(lifespan=lifespan)

app.add_exception_handler(AppError, app_error_handler)
app.openapi = with_error_response_schema(app)

app.include_router(auth_router)
app.include_router(me_router)
app.include_router(user_router)
