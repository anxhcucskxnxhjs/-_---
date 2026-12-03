import pytest
from models.product import Product
from models.cart import Cart
from models.user import User
from core.checkout import create_order, calculate_cart_total
from core.discounts import apply_auto_discount

def setup_order():
    """Готовит независимый набор для каждого сценария."""
    p = Product(1, "Монитор", 6000, "Техника", 2)
    return p, Cart(), User(1, "A", "a@b.ru", "+70000000000")

def test_discount():
    """Корзина и модуль скидки согласуют сумму."""
    p, c, _ = setup_order()
    c.add_product(p, 1)
    assert apply_auto_discount(calculate_cart_total(c, [p])) == 5400

def test_stock():
    """Успех списывает товар и очищает корзину."""
    p, c, u = setup_order()
    c.add_product(p, 1)
    order = create_order(c, u, [p])
    assert (order.total_sum, p.stock, c.items) == (5400, 1, {})
    assert order.items == {1: 1}

def test_refusal():
    """Недостача второй позиции исключает частичное списание."""
    p, c, u = setup_order()
    other = Product(2, "Кабель", 300, "Техника", 0)
    for item in (p, other):
        c.add_product(item, 1)
    with pytest.raises(ValueError):
        create_order(c, u, [p, other])
    assert (p.stock, c.items) == (2, {1: 1, 2: 1})
