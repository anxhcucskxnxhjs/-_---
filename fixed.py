def remove_books(books, title):
    """Удаляет все совпадения, сохраняя порядок других книг."""
    keep = []
    for book in books:
        if book != title:
            keep.append(book)
    books[:] = keep

for books, title, expected in [
    (["Маяк", "Лес", "Маяк", "Маяк"], "Маяк", ["Лес"]),
    (["Лес"], "Маяк", ["Лес"]),
    ([], "Маяк", []),
    (["Маяк", "Маяк"], "Маяк", []),
]:
    remove_books(books, title)
    assert books == expected
    print("Результат:", books, "— OK")
