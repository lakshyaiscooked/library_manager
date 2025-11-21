# -----------------------------------------
# Library Inventory Manager
# Semester 1 Python Project
# Author : Lakshya Sisodia
# Roll Number : 2501420021
# -----------------------------------------

# Book Class
class Book:
    def __init__(self, title, author, isbn, status="available"):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.status = status

    def issue(self):
        if self.status == "issued":
            raise Exception("Book is already issued.")
        self.status = "issued"

    def return_book(self):
        if self.status == "available":
            raise Exception("Book is already available.")
        self.status = "available"

    def is_available(self):
        return self.status == "available"

    def __str__(self):
        return f"{self.title} by {self.author} | ISBN: {self.isbn} | Status: {self.status}"


# Library Inventory Class
class LibraryInventory:
    def __init__(self):
        self.books = []  # list to store Book objects

    def add_book(self, book):
        self.books.append(book)

    def search_by_title(self, title):
        results = [book for book in self.books if title.lower() in book.title.lower()]
        if not results:
            raise Exception("No book found with that title.")
        return results

    def search_by_isbn(self, isbn):
        for book in self.books:
            if book.isbn == isbn:
                return book
        raise Exception("Book with given ISBN not found.")

    def display_all(self):
        if not self.books:
            print("No books in inventory.")
        for book in self.books:
            print(book)


# -----------------------------------------
# Testing the Program (Example Usage)
# -----------------------------------------

try:
    # Create some book objects
    b1 = Book("Harry Potter", "J.K. Rowling", "001")
    b2 = Book("Python Programming", "John Doe", "002")
    b3 = Book("Data Science Basics", "Jane Smith", "003")

    # Create inventory and add books
    inventory = LibraryInventory()
    inventory.add_book(b1)
    inventory.add_book(b2)
    inventory.add_book(b3)

    # Display all books
    print("---- All Books ----")
    inventory.display_all()

    # Search book by title
    print("\n---- Search by Title: 'Python' ----")
    matches = inventory.search_by_title("Python")
    for m in matches:
        print(m)

    # Issue a book
    print("\n---- Issuing Book: ISBN 001 ----")
    book_to_issue = inventory.search_by_isbn("001")
    book_to_issue.issue()
    print(book_to_issue)

    # Return a book
    print("\n---- Returning Book: ISBN 001 ----")
    book_to_issue.return_book()
    print(book_to_issue)

except Exception as e:
    print("Error:", e)