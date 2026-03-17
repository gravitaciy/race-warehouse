from datetime import datetime
from typing import Optional

from sqlalchemy import (
    CheckConstraint,
    ForeignKey,
    Index,
    Numeric,
    func,
    select,
    String,
    Text,
    UniqueConstraint,
)
from sqlalchemy.orm import DeclarativeBase, Mapped, column_property, mapped_column, relationship


class Base(DeclarativeBase):
    """Базовый класс для всех моделей."""
    pass


class Product(Base):
    """Модель товара (например, карбюратор, тормозной диск, шлем)."""

    __tablename__ = "products"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    sku: Mapped[str] = mapped_column(
        String(50),
        unique=True,
        index=True,
        nullable=False,
        comment="Уникальный артикул товара (например, KART-BREAK-PAD-001)",
    )
    name: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
        index=True,
        comment="Наименование товара",
    )
    description: Mapped[Optional[str]] = mapped_column(
        Text,
        comment="Подробное описание, характеристики (материал, совместимость)",
    )
    price: Mapped[float] = mapped_column(
        Numeric(10, 2),
        nullable=False,
        comment="Цена в рублях",
    )

    stocks: Mapped[list["Stock"]] = relationship(
        back_populates="product",
        cascade="all, delete-orphan",
    )
    movements_from: Mapped[list["StockMovement"]] = relationship(
        foreign_keys="[StockMovement.product_id]",
        back_populates="product",
    )

    __table_args__ = (
        Index(
            "ix_products_name_description",
            "name",
            "description",
            postgresql_using="gin",
            postgresql_ops={
                "name": "gin_trgm_ops",
                "description": "gin_trgm_ops",
            },
        ),
    )

    def __repr__(self) -> str:
        return f"<Product(id={self.id}, sku={self.sku}, name={self.name})>"


class Warehouse(Base):
    """Модель склада/магазина/гаража."""

    __tablename__ = "warehouses"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
        unique=True,
        comment="Название склада (например, 'Основной склад', 'Точка продаж на трассе')",
    )
    location: Mapped[Optional[str]] = mapped_column(
        String(255),
        comment="Адрес или локация",
    )

    stocks: Mapped[list["Stock"]] = relationship(
        back_populates="warehouse",
        cascade="all, delete-orphan",
    )
    movements_from: Mapped[list["StockMovement"]] = relationship(
        foreign_keys="[StockMovement.from_warehouse_id]",
        back_populates="from_warehouse",
    )
    movements_to: Mapped[list["StockMovement"]] = relationship(
        foreign_keys="[StockMovement.to_warehouse_id]",
        back_populates="to_warehouse",
    )

    def __repr__(self) -> str:
        return f"<Warehouse(id={self.id}, name={self.name})>"


class Stock(Base):
    """
    Текущий остаток товара на конкретном складе.
    Паттерн: Inventory Item (снэпшот текущего состояния).
    """

    __tablename__ = "stocks"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    product_id: Mapped[int] = mapped_column(
        ForeignKey("products.id", ondelete="CASCADE"),
        nullable=False,
    )
    warehouse_id: Mapped[int] = mapped_column(
        ForeignKey("warehouses.id", ondelete="CASCADE"),
        nullable=False,
    )
    quantity: Mapped[float] = mapped_column(
        Numeric(10, 3),
        nullable=False,
        default=0.0,
        comment="Количество (для шин — штуки, для масла — литры)",
    )

    product: Mapped["Product"] = relationship(back_populates="stocks")
    warehouse: Mapped["Warehouse"] = relationship(back_populates="stocks")

    __table_args__ = (
        UniqueConstraint(
            "product_id",
            "warehouse_id",
            name="uq_stocks_product_warehouse",
        ),
        CheckConstraint("quantity >= 0", name="check_stock_quantity_non_negative"),
        Index("ix_stocks_product_id", "product_id"),
        Index("ix_stocks_warehouse_id", "warehouse_id"),
    )

    def __repr__(self) -> str:
        return (
            f"<Stock(product_id={self.product_id}, "
            f"warehouse_id={self.warehouse_id}, qty={self.quantity})>"
        )


Product.total_stock = column_property(
    select(func.coalesce(func.sum(Stock.quantity), 0))
    .where(Stock.product_id == Product.id)
    .correlate_except(Stock)
    .scalar_subquery()
)


class StockMovement(Base):
    """
    Журнал движений товара (аудит).
    Реализует паттерн Transaction Log.
    """

    __tablename__ = "stock_movements"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    product_id: Mapped[int] = mapped_column(
        ForeignKey("products.id", ondelete="RESTRICT"),
        nullable=False,
    )
    from_warehouse_id: Mapped[Optional[int]] = mapped_column(
        ForeignKey("warehouses.id", ondelete="RESTRICT"),
        comment=(
            "Для receipt (приход) = null, для shipment (расход) = склад списания, "
            "для transfer = склад-отправитель"
        ),
    )
    to_warehouse_id: Mapped[Optional[int]] = mapped_column(
        ForeignKey("warehouses.id", ondelete="RESTRICT"),
        comment=(
            "Для receipt = склад получения, для shipment = null, "
            "для transfer = склад-получатель"
        ),
    )
    quantity: Mapped[float] = mapped_column(
        Numeric(10, 3),
        nullable=False,
        comment="Количество перемещаемого товара (всегда положительное)",
    )
    movement_type: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        comment="Тип операции: receipt (приход), shipment (расход), transfer (перемещение)",
    )
    comment: Mapped[Optional[str]] = mapped_column(
        Text,
        comment="Комментарий к операции (причина, номер заказа)",
    )
    created_at: Mapped[datetime] = mapped_column(
        default=datetime.utcnow,
        nullable=False,
        comment="Время совершения операции (для хронологии)",
    )

    # Денормализованные "имена" для удобной фильтрации через fastapi-querybuilder.
    product_name: Mapped[str] = column_property(
        select(Product.name)
        .where(Product.id == product_id)
        .scalar_subquery()
    )
    from_warehouse_name: Mapped[Optional[str]] = column_property(
        select(Warehouse.name)
        .where(Warehouse.id == from_warehouse_id)
        .scalar_subquery()
    )
    to_warehouse_name: Mapped[Optional[str]] = column_property(
        select(Warehouse.name)
        .where(Warehouse.id == to_warehouse_id)
        .scalar_subquery()
    )

    product: Mapped["Product"] = relationship(
        foreign_keys=[product_id],
        back_populates="movements_from",
    )
    from_warehouse: Mapped[Optional["Warehouse"]] = relationship(
        foreign_keys=[from_warehouse_id],
        back_populates="movements_from",
    )
    to_warehouse: Mapped[Optional["Warehouse"]] = relationship(
        foreign_keys=[to_warehouse_id],
        back_populates="movements_to",
    )

    __table_args__ = (
        CheckConstraint(
            """
            (movement_type = 'receipt' AND from_warehouse_id IS NULL AND to_warehouse_id IS NOT NULL)
            OR (movement_type = 'shipment' AND from_warehouse_id IS NOT NULL AND to_warehouse_id IS NULL)
            OR (movement_type = 'transfer' AND from_warehouse_id IS NOT NULL AND to_warehouse_id IS NOT NULL)
            """,
            name="check_movement_warehouses",
        ),
        CheckConstraint("quantity > 0", name="check_movement_quantity_positive"),
        Index(
            "ix_movements_product_warehouse",
            "product_id",
            "from_warehouse_id",
            "to_warehouse_id",
        ),
        Index("ix_movements_created_at", "created_at"),
    )

    def __repr__(self) -> str:
        return (
            f"<StockMovement(id={self.id}, "
            f"type={self.movement_type}, qty={self.quantity})>"
        )
