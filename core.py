# core.py

from utils import track_access, permission_check


class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    # __str__
    def __str__(self):
        return f"{self.title} by {self.author}"

    # __len__
    def __len__(self):
        return self.pages

    # __eq__
    def __eq__(self, other):
        return self.title == other.title and self.author == other.author


class Library:
    def __init__(self):
        self.books = []

    # make iterable
    def __getitem__(self, index):
        return self.books[index]

    def __len__(self):
        return len(self.books)

    @permission_check("Admin")
    def add_book(self, book, user_role=None):
        self.books.append(book)
        print(f"{book} added to library")

    @track_access
    def borrow_book(self, book_title):
        for book in self.books:
            if book.title == book_title:
                print(f"You borrowed {book}")
                return
        print("Book not found")

    @track_access
    def return_book(self, book_title):
        print(f"{book_title} returned")