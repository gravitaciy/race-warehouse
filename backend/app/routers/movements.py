from fastapi import APIRouter, Depends, HTTPException, status
from fastapi_pagination import Page
from fastapi_pagination.ext.sqlalchemy import paginate
from fastapi_querybuilder import QueryBuilder
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_session
from app.exceptions import EntityNotFoundError, InsufficientStockError
from app.models.models import StockMovement
from app.schemas.movement import (
    MovementRead,
    ReceiptCreate,
    ShipmentCreate,
    TransferCreate,
)
from app.services.movement_service import MovementService

router = APIRouter(prefix="/api/movements", tags=["Movements"])


@router.get("", response_model=Page[MovementRead])
async def get_movements(
    query=QueryBuilder(StockMovement),
    session: AsyncSession = Depends(get_session),
) -> Page[MovementRead]:
    return await paginate(session, query)


@router.post("/receipt", response_model=MovementRead, status_code=status.HTTP_201_CREATED)
async def create_receipt(
    data: ReceiptCreate,
    session: AsyncSession = Depends(get_session),
) -> MovementRead:
    service = MovementService(session)
    try:
        return await service.receipt(data)
    except EntityNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))


@router.post("/shipment", response_model=MovementRead, status_code=status.HTTP_201_CREATED)
async def create_shipment(
    data: ShipmentCreate,
    session: AsyncSession = Depends(get_session),
) -> MovementRead:
    service = MovementService(session)
    try:
        return await service.shipment(data)
    except EntityNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except InsufficientStockError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.post("/transfer", response_model=MovementRead, status_code=status.HTTP_201_CREATED)
async def create_transfer(
    data: TransferCreate,
    session: AsyncSession = Depends(get_session),
) -> MovementRead:
    service = MovementService(session)
    try:
        return await service.transfer(data)
    except EntityNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except InsufficientStockError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
