from fastapi import APIRouter, Depends
from fastapi_pagination import Page
from fastapi_pagination.ext.sqlalchemy import paginate
from fastapi_querybuilder import QueryBuilder
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_session
from app.models.models import Stock
from app.schemas.stock import StockRead

router = APIRouter(prefix="/api/stocks", tags=["Stocks"])


@router.get("", response_model=Page[StockRead])
async def get_stocks(
    query=QueryBuilder(Stock),
    session: AsyncSession = Depends(get_session),
) -> Page[StockRead]:
    return await paginate(session, query)
