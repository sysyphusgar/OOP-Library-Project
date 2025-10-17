from library import Library
from books import PhysicalBook
from users import Student, Professor, ApplicantProtocol

library = Library("Platzi Library")

student = Student("Luis", "1123123123", "Systems")
student_1 = Student("Jose", "56789", "Health")
professor = Professor("Felipe", "123123123")
users: list[ApplicantProtocol] = [student, student_1, professor]

my_book = PhysicalBook(
    "One Hundred Years of Solitude",
    "Gabriel Garcia Marquez",
    "9781644734728",
    True,
)
my_unavailable_book = PhysicalBook(
    "Unavailable",
    "Luis",
    "56789",
    True,
)
another_book = PhysicalBook(
    "The Little Prince",
    "Saint-Exupéry",
    "9781644731234728",
    True,
)

library.books = [my_book, my_unavailable_book, another_book]

print(library.books)
