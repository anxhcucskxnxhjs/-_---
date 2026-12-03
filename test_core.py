from core.discounts import apply_auto_discount

def test_threshold():
    """Порог включён в диапазон скидки."""
    assert apply_auto_discount(4999) == 4999
    assert apply_auto_discount(5000) == 4500
