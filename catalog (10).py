def filter_by_category(products, category):
    """Отбирает товары заданной категории."""
    return [p for p in products if p.category == category]

def filter_by_price(products, min_price, max_price):
    """Включает обе границы диапазона."""
    return [p for p in products
            if min_price <= p.price <= max_price]

def search_by_name(products, query):
    """Ищет подстроку без учёта регистра."""
    return [p for p in products
            if query.casefold() in p.name.casefold()]
