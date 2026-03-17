from fastapi import APIRouter, Depends, HTTPException, status
from fastapi_pagination import Page
from fastapi_pagination.ext.sqlalchemy import paginate
from fastapi_querybuilder import QueryBuilder
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_session
from app.models.models import Product
from app.schemas.product import ProductCreate, ProductDetail, ProductRead
from app.services.product_service import ProductService

router = APIRouter(prefix="/api/products", tags=["Products"])


@router.get("", response_model=Page[ProductRead])
async def get_products(
    query=QueryBuilder(Product),
    session: AsyncSession = Depends(get_session),
) -> Page[ProductRead]:
    return await paginate(session, query)


@router.post("", response_model=ProductRead, status_code=status.HTTP_201_CREATED)
async def create_product(
    data: ProductCreate,
    session: AsyncSession = Depends(get_session),
) -> ProductRead:
    service = ProductService(session)
    return await service.create(data)


@router.get("/{product_id}", response_model=ProductDetail)
async def get_product(
    product_id: int,
    session: AsyncSession = Depends(get_session),
) -> ProductDetail:
    service = ProductService(session)
    product = await service.get_by_id(product_id)
    if product is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Товар с id={product_id} не найден",
        )
    return product
