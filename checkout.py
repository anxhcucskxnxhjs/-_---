from models.order import Order
from utils.generators import generate_order_id
from core.discounts import apply_auto_discount

def calculate_cart_total(cart, products):
    """Сумма по текущим ценам до скидки."""
    prices = {p.id: p.price for p in products}
    return sum(prices[k] * n for k, n in cart.items.items())

def create_order(cart, user, products):
    """Проверяет весь заказ до первого списания."""
    stock = {p.id: p for p in products}
    if not cart.items:
        raise ValueError("Корзина пуста")
    for k, n in cart.items.items():
        if k not in stock or stock[k].stock < n:
            raise ValueError("Недостаточно товара")
    total = calculate_cart_total(cart, products)
    order = Order(generate_order_id(), user.id,
                  cart.items.copy(), apply_auto_discount(total))
    for k, n in cart.items.items():
        stock[k].decrease_stock(n)
    cart.clear()
    return order
