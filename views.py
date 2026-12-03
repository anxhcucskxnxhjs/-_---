from utils.formatters import format_price, format_table

def display_products(products):
    """Показывает каталог и остатки."""
    print(format_table(["ID", "Товар", "Цена", "Остаток"],
          [(p.id, p.name, format_price(p.price), p.stock)
           for p in products]))

def display_cart(cart, products):
    """Показывает выбранные позиции."""
    print("Корзина:", [(p.name, cart.items[p.id])
          for p in products if p.id in cart.items])

def display_receipt(order):
    """Печатает чек по снимку заказа."""
    print("Чек", order.id)
    for key, n in order.items.items():
        print("Товар", key, "—", n, "шт.")
    print("К оплате:", format_price(order.total_sum))
