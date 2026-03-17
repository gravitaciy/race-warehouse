from pydantic import BaseModel, ConfigDict, Field


class WarehouseCreate(BaseModel):
    name: str = Field(..., max_length=100, examples=["Основной склад"])
    location: str | None = Field(None, max_length=255, examples=["г. Москва, ул. Трековая, д. 1"])


class WarehouseRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    location: str | None = None
