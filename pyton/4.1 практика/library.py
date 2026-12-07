class Book:
    """Книга в библиотеке (без @property)."""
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
class Reader:
    def __init__(self, name):
        self.name = name
        self.books = []        
        self.pages_read = 0   
class Library:
    def __init__(self):
        self._books = []       
    def add_book(self, book):
        self._books.append(book)
    def find_by_isbn(self, isbn):
        for book in self._books:
            if book.isbn == isbn:
                return book
        return None
    def find_by_author(self, author):
        return [b for b in self._books if b.author == author]
    def lend(self, isbn, reader):
        book = self.find_by_isbn(isbn)
        if book is None:
            raise KeyError(f"Книги с ISBN {isbn} нет в фонде")
        if not book.is_available:
            raise ValueError("Книга уже выдана")
        book.borrow()
        reader.books.append(book)
    def take_back(self, isbn, reader, pages_read):
        book = self.find_by_isbn(isbn)
        if book is None or book not in reader.books:
            raise ValueError("У читателя нет этой книги")
        if not (0 <= pages_read <= book.pages):
            raise ValueError(f"В книге всего {book.pages} страниц")
        book.give_back(pages_read)
        reader.books.remove(book)
        reader.pages_read += pages_read
    def available(self):
        return [b for b in self._books if b.is_available]
    def unfinished(self):
        return [b for b in self._books
                if 0 < b.last_read_pages < b.pages]
    def __len__(self):
        return len(self._books)
