def format_price(price):
    """Форматирует рубли с копейками."""
    return f"{price:,.2f} ₽".replace(",", " ")

def format_table(headers, rows):
    """Собирает строки таблицы для терминала."""
    values = [headers, *rows]
    widths = [max(len(str(x)) for x in col)
              for col in zip(*values)]
    return "\n".join("  ".join(str(x).ljust(w)
        for x, w in zip(row, widths)) for row in values)
