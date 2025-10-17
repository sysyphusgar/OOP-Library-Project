class Library:
    def __init__(self, name) -> None:
        self.name = name
        self.books = []
        self.users = []

    def available_books(self):
        return [book.title for book in self.books if book.available]