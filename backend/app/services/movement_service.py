from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import IntegrityError

from app.exceptions import EntityNotFoundError, InsufficientStockError
from app.models.models import Product, Stock, StockMovement, Warehouse
from app.schemas.movement import ReceiptCreate, ShipmentCreate, TransferCreate


class MovementService:
    """Сервис для операций движения товаров (приход, расход, перемещение)."""

    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def _validate_exists(
        self,
        model: type[Product] | type[Warehouse],
        entity_id: int,
        label: str,
    ) -> None:
        stmt = select(model).where(model.id == entity_id)
        result = await self.session.execute(stmt)
        if result.scalar_one_or_none() is None:
            raise EntityNotFoundError(label, entity_id)

    async def _get_or_create_stock(
        self,
        product_id: int,
        warehouse_id: int,
    ) -> Stock:
        """
        Получить (с блокировкой) или создать строку остатка.

        Важно: под конкурентной нагрузкой возможна гонка создания одной и той же
        пары (product_id, warehouse_id). Тогда flush() упадёт по unique-constraint —
        в этом случае повторяем SELECT.
        """
        stmt = (
            select(Stock)
            .where(
                Stock.product_id == product_id,
                Stock.warehouse_id == warehouse_id,
            )
            .with_for_update()
        )
        result = await self.session.execute(stmt)
        stock = result.scalar_one_or_none()
        if stock is not None:
            return stock

        stock = Stock(
            product_id=product_id,
            warehouse_id=warehouse_id,
            quantity=0,
        )
        self.session.add(stock)
        try:
            await self.session.flush()
            return stock
        except IntegrityError:
            await self.session.rollback()
            result = await self.session.execute(stmt)
            stock = result.scalar_one()
            return stock

    async def receipt(self, data: ReceiptCreate) -> StockMovement:
        """Оприходование (приход) товара на склад."""
        async with self.session.begin():
            await self._validate_exists(Product, data.product_id, "Товар")
            await self._validate_exists(Warehouse, data.warehouse_id, "Склад")

            stock = await self._get_or_create_stock(data.product_id, data.warehouse_id)
            stock.quantity = float(stock.quantity) + data.quantity

            movement = StockMovement(
                product_id=data.product_id,
                from_warehouse_id=None,
                to_warehouse_id=data.warehouse_id,
                quantity=data.quantity,
                movement_type="receipt",
                comment=data.comment,
            )
            self.session.add(movement)
        await self.session.refresh(movement)
        return movement

    async def shipment(self, data: ShipmentCreate) -> StockMovement:
        """Списание (расход) товара со склада."""
        async with self.session.begin():
            await self._validate_exists(Product, data.product_id, "Товар")
            await self._validate_exists(Warehouse, data.warehouse_id, "Склад")

            stock = await self._get_or_create_stock(data.product_id, data.warehouse_id)

            available = float(stock.quantity)
            if available < data.quantity:
                raise InsufficientStockError(available, data.quantity)

            stock.quantity = available - data.quantity

            movement = StockMovement(
                product_id=data.product_id,
                from_warehouse_id=data.warehouse_id,
                to_warehouse_id=None,
                quantity=data.quantity,
                movement_type="shipment",
                comment=data.comment,
            )
            self.session.add(movement)
        await self.session.refresh(movement)
        return movement

    async def transfer(self, data: TransferCreate) -> StockMovement:
        """Перемещение товара между складами."""
        async with self.session.begin():
            await self._validate_exists(Product, data.product_id, "Товар")
            await self._validate_exists(Warehouse, data.from_warehouse_id, "Склад-отправитель")
            await self._validate_exists(Warehouse, data.to_warehouse_id, "Склад-получатель")

            source = await self._get_or_create_stock(data.product_id, data.from_warehouse_id)

            available = float(source.quantity)
            if available < data.quantity:
                raise InsufficientStockError(available, data.quantity)

            source.quantity = available - data.quantity

            dest = await self._get_or_create_stock(data.product_id, data.to_warehouse_id)
            dest.quantity = float(dest.quantity) + data.quantity

            movement = StockMovement(
                product_id=data.product_id,
                from_warehouse_id=data.from_warehouse_id,
                to_warehouse_id=data.to_warehouse_id,
                quantity=data.quantity,
                movement_type="transfer",
                comment=data.comment,
            )
            self.session.add(movement)
        await self.session.refresh(movement)
        return movement
