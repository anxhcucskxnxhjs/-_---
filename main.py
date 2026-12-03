from models.product import Product
from models.user import User
from models.cart import Cart
from core import catalog
from core.checkout import create_order
from ui import menus, views

def main():
    """Связывает ввод пользователя и операции магазина."""
    goods = [Product(1, "Монитор", 6000, "Техника", 2),
             Product(2, "Кабель", 300, "Техника", 8)]
    user = User(1, "Покупатель", "a@example.org", "+70000000000")
    cart = Cart()
    ask = menus.get_user_input
    while True:
        action = menus.show_main_menu()
        try:
            if action == "0":
                return
            if action == "1":
                mode = menus.show_catalog_menu()
                rows = goods
                if mode == "2":
                    rows = catalog.search_by_name(goods, ask("Название: "))
                elif mode == "3":
                    rows = catalog.filter_by_category(goods, ask("Категория: "))
                elif mode == "4":
                    rows = catalog.filter_by_price(goods,
                           float(ask("От: ")), float(ask("До: ")))
                views.display_products(rows)
            elif action == "2":
                views.display_cart(cart, goods)
                mode = menus.show_cart_menu()
                if mode == "1":
                    key = int(ask("ID: "))
                    product = next((p for p in goods if p.id == key), None)
                    if product is None:
                        raise ValueError("Неизвестный товар")
                    cart.add_product(product, int(ask("Количество: ")))
                elif mode == "2":
                    cart.remove_product(int(ask("ID: ")))
            elif action == "3":
                views.display_receipt(create_order(cart, user, goods))
        except ValueError as error:
            print("Ошибка:", error)

if __name__ == "__main__":
    main()
