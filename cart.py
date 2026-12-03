from dataclasses import dataclass, field

@dataclass
class Cart:
    """Корзина хранит количество по ID товара."""
    items: dict = field(default_factory=dict)

    def add_product(self, product, quantity):
        """Добавляет целое положительное количество."""
        if type(quantity) is not int or quantity < 1:
            raise ValueError("Неверное количество")
        key = product.id
        self.items[key] = self.items.get(key, 0) + quantity

    def remove_product(self, product_id):
        """Удаляет строку из корзины."""
        self.items.pop(product_id, None)

    def clear(self):
        """Очищает корзину."""
        self.items.clear()

    def get_total_items(self):
        """Считает экземпляры товаров."""
        return sum(self.items.values())
