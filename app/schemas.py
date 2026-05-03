from pydantic import BaseModel, EmailStr, conint, constr
from typing import Optional


class ProductBase(BaseModel):
    title: str
    price: float
    count: int
    description: str


class ProductCreate(ProductBase):
    pass


class ProductResponse(ProductBase):
    id: int

    class Config:
        from_attributes = True


class UserCreate(BaseModel):
    username: str
    age: conint(gt=18)
    email: EmailStr
    password: constr(min_length=8, max_length=16)
    phone: Optional[str] = 'Unknown'


class UserResponse(BaseModel):
    id: int
    username: str
    age: int


class ErrorResponse(BaseModel):
    error: str
    message: str
    status_code: int