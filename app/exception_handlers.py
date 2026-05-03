from fastapi import Request, status
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from app.exceptions import CustomExceptionA, CustomExceptionB, UserValidationError
from app.schemas import ErrorResponse


async def custom_exception_a_handler(request: Request, exc: CustomExceptionA):
    return JSONResponse(
        status_code=exc.status_code,
        content=ErrorResponse(
            error="Conflict",
            message=exc.message,
            status_code=exc.status_code
        ).model_dump()
    )


async def custom_exception_b_handler(request: Request, exc: CustomExceptionB):
    return JSONResponse(
        status_code=exc.status_code,
        content=ErrorResponse(
            error="Not Found",
            message=exc.message,
            status_code=exc.status_code
        ).model_dump()
    )


async def user_validation_error_handler(request: Request, exc: UserValidationError):
    return JSONResponse(
        status_code=exc.status_code,
        content=ErrorResponse(
            error="Validation Error",
            message=exc.message,
            status_code=exc.status_code
        ).model_dump()
    )


async def request_validation_error_handler(request: Request, exc: RequestValidationError):
    errors = []
    for error in exc.errors():
        errors.append({
            "field": ".".join(str(loc) for loc in error['loc']),
            "message": error['msg']
        })
    
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={
            "error": "Validation Error",
            "message": "Invalid request data",
            "status_code": 422,
            "details": errors
        }
    )