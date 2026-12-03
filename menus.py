def get_user_input(prompt):
    """Возвращает строку; EOF завершает сеанс."""
    try:
        return input(prompt).strip()
    except EOFError:
        raise SystemExit(0)

def show_main_menu():
    """Запрашивает основное действие."""
    return get_user_input("1 Каталог | 2 Корзина | 3 Заказ | 0 Выход > ")

def show_catalog_menu():
    """Предлагает способы отбора."""
    return get_user_input("1 Все | 2 Поиск | 3 Категория | 4 Цены > ")

def show_cart_menu():
    """Запрашивает операцию с корзиной."""
    return get_user_input("1 Добавить | 2 Удалить | 0 Назад > ")
