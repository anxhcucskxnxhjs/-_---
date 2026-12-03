def remove_books(books, title):
    if title in books:
        books.remove(title)

books = ["Маяк", "Лес", "Маяк", "Маяк"]
remove_books(books, "Маяк")
print(books)
