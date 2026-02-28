# main.py

from core import Book, Library


def borrow_item(item):
    # Duck typing
    print(f"Borrowing: {item.title}")


def main():
    library = Library()

    book1 = Book("Python Basics", "John Doe", 200)
    book2 = Book("Python Basics", "John Doe", 200)
    book3 = Book("AI Guide", "Jane Smith", 300)

    # Test __str__
    print(book1)

    # Test __len__
    print(len(book1))

    # Test __eq__
    print(book1 == book2)

    # Add books (Admin only)
    library.add_book(book1, user_role="Admin")
    library.add_book(book3, user_role="User")  # should fail

    # Iterate library
    for book in library:
        print(book)

    # Borrow / return
    library.borrow_book("Python Basics")
    library.return_book("Python Basics")

    # Duck typing test
    borrow_item(book1)

    class Dummy:
        def __init__(self):
            self.title = "Fake Book"

    fake = Dummy()
    borrow_item(fake)


if __name__ == "__main__":
    main()