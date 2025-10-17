from typing import Protocol


class RequesterProtocol(Protocol):
    def request_book(self, title: str) -> str:
        """Method that any requester must implement"""
        ...


class User:
    def __init__(self, name, id_number):
        self.name = name
        self.id_number = id_number
        self.borrowed_books = []

    def request_book(self, title):
        return f"Book request '{title}' submitted"


class Student(User):
    def __init__(self, name, id_number, major):
        super().__init__(name, id_number)
        self.major = major
        self.book_limit = 3

    def request_book(self, title):
        if len(self.borrowed_books) < self.book_limit:
            self.borrowed_books.append(title)
            return f"Loan of book: {title} authorized"
        else:
            return f"You cannot borrow more books, limit reached: {self.book_limit}"


class Professor(User):
    def __init__(self, name, id_number):
        super().__init__(name, id_number)
        self.book_limit = None

    def request_book(self, title):
        self.borrowed_books.append(title)
        return f"Loan of book: {title} authorized"
