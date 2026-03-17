from sqlalchemy.ext.asyncio import AsyncSession

from app.models.models import Warehouse
from app.schemas.warehouse import WarehouseCreate


class WarehouseService:
    """Сервис для работы со складами."""

    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def create(self, data: WarehouseCreate) -> Warehouse:
        warehouse = Warehouse(**data.model_dump())
        self.session.add(warehouse)
        await self.session.commit()
        await self.session.refresh(warehouse)
        return warehouse
