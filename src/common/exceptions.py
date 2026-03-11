from abc import ABC


class AppError(Exception, ABC):
    status_code: int
    detail: str

    def __init__(self, detail: str | None = None):
        message = detail or self.__class__.detail
        super().__init__(message)
        self.detail = message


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
