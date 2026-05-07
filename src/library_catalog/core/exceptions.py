from fastapi import HTTPException, FastAPI, Request
from typing import Any
from fastapi.responses import JSONResponse


class AppException(HTTPException):
    """Базовое исключение для всего класса"""
    def __init__(self, message: str, status_code: int = 400):
        super().__init__(
            status_code = status_code,
            detail={
                "error": self.__class__.__name__,
                "message": message
            }
        )

class NotFoundException(AppException):
    """Исключение когда не найден"""
    def __init__(self, resource: str, identifier: Any):
        super().__init__(
            message=f"{resource} with {identifier} not found",
            status_code=404
        )


def register_exception_handlers(app: FastAPI) -> None:
    """Зарегистрировать обработчики исключений."""

    @app.exception_handler(AppException)
    async def app_exception_handler(request: Request, exc: AppException):
        return JSONResponse(
            status_code=exc.status_code,
            content={"detail": exc.message},
        )