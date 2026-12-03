import sys
from debug import DebugLogger

class Catalog:
    def __init__(self, logger):
        self.rows = {}
        self.log = logger

    def add(self, key, title):
        self.log.query("INSERT id=%s title=%r", key, title)
        if key in self.rows:
            self.log.error("Повтор первичного ключа")
            return False
        self.rows[key] = title
        self.log.info("Книга добавлена")
        return True

    def search(self, title):
        self.log.query("SELECT WHERE title=%r", title)
        return [k for k, v in self.rows.items() if v == title]

    def delete(self, key):
        self.log.query("DELETE WHERE id=%s", key)
        if key not in self.rows:
            self.log.error("Идентификатор отсутствует")
            return False
        del self.rows[key]
        return True

if __name__ == "__main__":
    db = Catalog(DebugLogger(sys.argv[1]))
    assert db.add(7, "Маяк")
    assert not db.add(7, "Лес")
    assert db.search("Маяк") == [7]
    assert db.delete(7)
    assert not db.delete(7)
