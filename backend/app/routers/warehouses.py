from fastapi import APIRouter, Depends, status
from fastapi_pagination import Page
from fastapi_pagination.ext.sqlalchemy import paginate
from fastapi_querybuilder import QueryBuilder
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_session
from app.models.models import Warehouse
from app.schemas.warehouse import WarehouseCreate, WarehouseRead
from app.services.warehouse_service import WarehouseService

router = APIRouter(prefix="/api/warehouses", tags=["Warehouses"])


@router.get("", response_model=Page[WarehouseRead])
async def get_warehouses(
    query=QueryBuilder(Warehouse),
    session: AsyncSession = Depends(get_session),
) -> Page[WarehouseRead]:
    return await paginate(session, query)


@router.post("", response_model=WarehouseRead, status_code=status.HTTP_201_CREATED)
async def create_warehouse(
    data: WarehouseCreate,
    session: AsyncSession = Depends(get_session),
) -> WarehouseRead:
    service = WarehouseService(session)
    return await service.create(data)
