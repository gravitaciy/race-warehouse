from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class ReceiptCreate(BaseModel):
    product_id: int
    warehouse_id: int
    quantity: float = Field(..., gt=0)
    comment: str | None = None


class ShipmentCreate(BaseModel):
    product_id: int
    warehouse_id: int
    quantity: float = Field(..., gt=0)
    comment: str | None = None


class TransferCreate(BaseModel):
    product_id: int
    from_warehouse_id: int
    to_warehouse_id: int
    quantity: float = Field(..., gt=0)
    comment: str | None = None


class MovementRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    product_id: int
    product_name: str | None = None
    from_warehouse_id: int | None = None
    from_warehouse_name: str | None = None
    to_warehouse_id: int | None = None
    to_warehouse_name: str | None = None
    quantity: float
    movement_type: str
    comment: str | None = None
    created_at: datetime
