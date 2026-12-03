from dataclasses import dataclass, field
from datetime import datetime

@dataclass
class Order:
    """Снимок заказа после проверки остатков."""
    id: str
    user_id: int
    items: dict
    total_sum: float
    status: str = "new"
    created_at: datetime = field(default_factory=datetime.now)
