from uuid import uuid4

def generate_order_id():
    """Создаёт индивидуальный номер заказа."""
    return "ORD-" + uuid4().hex
