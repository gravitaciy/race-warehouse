from pydantic import BaseModel, ConfigDict, Field


class ProductCreate(BaseModel):
    sku: str = Field(..., max_length=50, examples=["KART-BRAKE-PAD-001"])
    name: str = Field(..., max_length=255, examples=["Тормозные колодки CRG"])
    description: str | None = Field(None, examples=["Комплект тормозных колодок для CRG, материал — керамика"])
    price: float = Field(..., gt=0, examples=[4500.00])


class ProductRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    sku: str
    name: str
    description: str | None = None
    price: float
    total_stock: float = 0


class WarehouseInStock(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    location: str | None = None


class StockWithWarehouse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    warehouse_id: int
    quantity: float
    warehouse: WarehouseInStock


class ProductDetail(ProductRead):
    stocks: list[StockWithWarehouse] = []
