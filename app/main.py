from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from app.exceptions import CustomExceptionA, CustomExceptionB, UserValidationError
from app.exception_handlers import (
    custom_exception_a_handler,
    custom_exception_b_handler,
    user_validation_error_handler,
    request_validation_error_handler
)
from app.routers import products, users
from app.database import init_db, close_db
from contextlib import asynccontextmanager


@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    yield
    await close_db()


app = FastAPI(
    title="Control Work #4",
    description="FastAPI application with migrations, error handling, and tests",
    version="1.0.0",
    lifespan=lifespan
)

app.add_exception_handler(CustomExceptionA, custom_exception_a_handler)
app.add_exception_handler(CustomExceptionB, custom_exception_b_handler)
app.add_exception_handler(UserValidationError, user_validation_error_handler)
app.add_exception_handler(RequestValidationError, request_validation_error_handler)

app.include_router(products.router)
app.include_router(users.router)


@app.get("/")
async def root():
    return {"message": "Control Work #4 API"}