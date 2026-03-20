class Library:
    def __init__(self):
        self.books = {}

    def add_book(self, title, author):
        if not title or not author or not isinstance(title, str) or not isinstance(author, str):
            raise ValueError("Название и автор должны быть непустыми строками")
        if title in self.books:
            raise ValueError("Книга уже существует")
        self.books[title] = {'author': author, 'available': True}

    def issue_book(self, title):
        if title not in self.books:
            raise ValueError("Книга не найдена")
        if not self.books[title]['available']:
            raise ValueError("Книга уже выдана")
        self.books[title]['available'] = False

    def return_book(self, title):
        if title not in self.books:
            raise ValueError("Книга не найдена")
        if self.books[title]['available']:
            raise ValueError("Книга не выдана")
        self.books[title]['available'] = True

    def get_available_count(self):
        return sum(1 for book in self.books.values() if book['available'])

    def get_issued_count(self):
        return len(self.books) - self.get_available_count()

    def get_book_info(self, title):
        return self.books.get(title)
