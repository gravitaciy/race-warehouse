class EntityNotFoundError(Exception):
    """Сущность не найдена в базе данных."""

    def __init__(self, entity: str, entity_id: int) -> None:
        self.entity = entity
        self.entity_id = entity_id
        super().__init__(f"{entity} с id={entity_id} не найден")


class InsufficientStockError(Exception):
    """Недостаточно товара на складе для выполнения операции."""

    def __init__(self, available: float, requested: float) -> None:
        self.available = available
        self.requested = requested
        super().__init__(
            f"Недостаточно товара на складе: доступно {available}, запрошено {requested}"
        )
