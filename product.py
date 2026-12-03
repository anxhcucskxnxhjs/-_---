from dataclasses import dataclass

@dataclass
class Product:
    """Карточка товара и доступный остаток."""
    id: int
    name: str
    price: float
    category: str
    stock: int

    def decrease_stock(self, amount):
        """Списывает доступное количество."""
        if amount <= 0 or amount > self.stock:
            return False
        self.stock -= amount
        return True

    def __str__(self):
        return f"{self.name} ({self.stock} шт.)"
