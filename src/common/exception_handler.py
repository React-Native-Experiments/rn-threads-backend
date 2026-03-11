from fastapi import Request
from fastapi.responses import JSONResponse

from .exceptions import AppError


async def app_error_handler(_: Request, exc: Exception) -> JSONResponse:
    assert isinstance(exc, AppError)
    return JSONResponse(status_code=exc.status_code, content={"detail": exc.detail})
