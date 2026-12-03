def apply_percentage(total_sum, percent):
    """Округляет итог до копеек."""
    return round(total_sum * (1 - percent / 100), 2)

def apply_auto_discount(total_sum):
    """Скидка 10 % действует от 5000 рублей включительно."""
    return apply_percentage(total_sum, 10 if total_sum >= 5000 else 0)
