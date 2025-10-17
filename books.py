from typing import Protocol


class BookProtocol(Protocol):
    def lend(self) -> str:
        """Method to lend a book"""
        ...

    def return_book(self) -> str:
        """Method to return a book"""
        ...

    def calculate_duration(self) -> str:
        """Calculates the loan duration"""
        ...


class Book:
    def __init__(self, title, author, isbn, available=True):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.available = available
        self.__times_borrowed = 0

    def __str__(self):
        return f"{self.title} by {self.author} available: {self.available}"

    def lend(self):
        if self.available:
            self.available = False
            self.__times_borrowed += 1
            return f"'{self.title}' lent successfully. Total loans: {self.__times_borrowed}"
        return f"'{self.title}' is not available"

    def return_book(self):
        self.available = True
        return f"'{self.title}' returned and available again"

    def is_popular(self):
        return self.__times_borrowed > 5

    def get_times_borrowed(self):
        return self.__times_borrowed

    def set_times_borrowed(self, times_borrowed):
        self.__times_borrowed = times_borrowed


class PhysicalBook(Book):
    def calculate_duration(self):
        return "7 days"


class DigitalBook(Book):
    def calculate_duration(self):
        return "14 days"