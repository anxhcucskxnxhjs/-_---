import re

def validate_email(value):
    """Проверяет базовую форму адреса."""
    return bool(re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", value))

def validate_phone(value):
    """Проверяет префикс +7 и десять цифр."""
    return bool(re.fullmatch(r"\+7[0-9]{10}", value))

def validate_positive_int(value):
    """Отсекает нулевые и дробные значения."""
    return type(value) is int and value > 0

def validate_price(price):
    """Цена должна быть положительной."""
    return price > 0
