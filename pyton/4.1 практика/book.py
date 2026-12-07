class Book:
    """Книга в библиотеке (версия БЕЗ @property — НЕ соответствует требованиям задания)."""
    def __init__(self, title, author, isbn, year, pages):
        if pages <= 0:
            raise ValueError("Число страниц должно быть положительным")
        self.title = title
        self.author = author
        self.isbn = isbn
        self.year = year
        self.pages = pages
        self.is_available = True
        self.last_read_pages = 0
    def borrow(self):
        if not self.is_available:
            raise ValueError("Книга уже выдана")
        self.is_available = False
    def give_back(self, pages_read):
        if self.is_available:
            raise ValueError("Книга и так на полке")
        if not (0 <= pages_read <= self.pages):
            raise ValueError(f"В книге всего {self.pages} страниц")
        self.is_available = True
        self.last_read_pages = pages_read
    def __eq__(self, other):
        if not isinstance(other, Book):
            return NotImplemented
        return self.isbn == other.isbn
    def __lt__(self, other):
        if not isinstance(other, Book):
            return NotImplemented
        return self.year < other.year
    def __hash__(self):
        return hash(self.isbn)
    def __repr__(self):
        return (f"Book({self.title!r}, {self.author!r}, "
                f"{self.isbn!r}, {self.year}, {self.pages})")
