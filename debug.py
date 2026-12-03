import logging

class DebugLogger:
    """Управляет выводом учебной базы книг."""
    def __init__(self, level):
        self.log = logging.getLogger("books")
        logging.basicConfig(
            format="%(asctime)s %(levelname)s %(funcName)s: "
                   "%(message)s", datefmt="%H:%M:%S")
        self.log.setLevel(level)

    def query(self, text, *args):
        self.log.debug(text, *args, stacklevel=2)

    def info(self, text):
        self.log.info(text, stacklevel=2)

    def error(self, text):
        self.log.error(text, stacklevel=2)
