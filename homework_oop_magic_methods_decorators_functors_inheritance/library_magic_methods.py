# 2. Створіть клас Library, який буде представляти бібліотеку.
#    Бібліотека повинна містити список книг. Для роботи з об’єктами цього класу
#    реалізуйте перевантаження операторів.
#    Для книги також створіть клас, перевантажте рядкове представлення (str).
#    Для книги реалізуйте оператори порівняння за кількістю сторінок.
#    Реалізуйте property для полів книги.
#
#    У бібліотеці необхідно реалізувати такі методи:
#    - додавання книги в бібліотеку — має бути метод і оператор +=, який додає книгу
#    - видалення книги — метод і оператор -=
#    - перевірка, чи міститься книга в бібліотеці — оператор in
#    - перевантажити len, який буде повертати кількість книг у бібліотеці
class Book:
    def __init__(self, title, author, pages):
        self.__title = title
        self.__author = author
        self.__pages = pages

    @property
    def title(self):
        return self.__title

    @title.setter
    def title(self, value):
        self.__title = value

    @property
    def author(self):
        return self.__author

    @author.setter
    def author(self, value):
        self.__author = value

    @property
    def pages(self):
        return self.__pages

    @pages.setter
    def pages(self, value):
        self.__pages = value

    def __str__(self):
        return f"{self.title} by {self.author}, {self.pages} pages"

    def __eq__(self, other):
        return self.pages == other.pages

    def __lt__(self, other):
        return self.pages < other.pages

    def __le__(self, other):
        return self.pages <= other.pages

    def __gt__(self, other):
        return self.pages > other.pages

    def __ge__(self, other):
        return self.pages >= other.pages


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def remove_book(self, book):
        if book in self.books:
            self.books.remove(book)

    def find_book_by_title(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                return str(book)
        return "Book not found."

    def __iadd__(self, book):
        self.add_book(book)
        return self

    def __isub__(self, book):
        self.remove_book(book)
        return self

    def __contains__(self, book):
        return book in self.books

    def __len__(self):
        return len(self.books)


def demo_library_magic_methods():
    print("Task 2:")

    library = Library()
    book1 = Book("Flowers for Algernon", "Daniel Keyes", 311)
    book2 = Book("The Fifth Sally", "Daniel Keyes", 267)
    book3 = Book("The Minds of Billy Milligan", "Daniel Keyes", 456)

    library.add_book(book1)
    library += book2
    library += book3

    print("Library books count:", len(library))
    print("Book in library:", book2 in library)
    print("Find by title:", library.find_book_by_title("Flowers for Algernon"))
    print("Compare pages (book3 > book1):", book3 > book1)
    print("Book string:", str(book2))

    library -= book2
    print("Library books count after remove:", len(library))
    print("Book in library after remove:", book2 in library)
