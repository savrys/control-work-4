from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import get_db
from app.models import Product
from app.schemas import ProductCreate, ProductResponse
from app.exceptions import CustomExceptionA, CustomExceptionB

router = APIRouter(prefix="/products", tags=["products"])


@router.post("/", response_model=ProductResponse, status_code=201)
async def create_product(product: ProductCreate, db: AsyncSession = Depends(get_db)):
    if product.price < 0:
        raise CustomExceptionA(message="Product price cannot be negative")
    
    if product.count < 0:
        raise CustomExceptionA(message="Product count cannot be negative")
    
    db_product = Product(**product.model_dump())
    db.add(db_product)
    await db.commit()
    await db.refresh(db_product)
    return db_product


@router.get("/{product_id}", response_model=ProductResponse)
async def get_product(product_id: int, db: AsyncSession = Depends(get_db)):
    db_product = await db.get(Product, product_id)
    
    if db_product is None:
        raise CustomExceptionB(message=f"Product with id {product_id} not found")
    
    return db_product


@router.delete("/{product_id}", status_code=204)
async def delete_product(product_id: int, db: AsyncSession = Depends(get_db)):
    db_product = await db.get(Product, product_id)
    
    if db_product is None:
        raise CustomExceptionB(message=f"Product with id {product_id} not found")
    
    await db.delete(db_product)
    await db.commit()
    return None