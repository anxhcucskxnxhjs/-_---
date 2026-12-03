import pytest
from models.cart import Cart
from models.product import Product

def test_zero_quantity():
    """Ноль единиц добавить нельзя."""
    with pytest.raises(ValueError):
        Cart().add_product(Product(1, "Кабель", 300, "Техника", 1), 0)
