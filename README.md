# Library Inventory Manager (Single File Version)
Semester 1 Python Project
Author: Lakshya Sisodia

This project demonstrates basic Object-Oriented Programming (OOP) in Python using a simple library inventory system. The entire program is written in one Python file, without CLI, JSON, or file handling.

## Features

### Book Class
- Stores title, author, ISBN, and status
- Methods included:
  - issue()
  - return_book()
  - is_available()
  - __str__()

### LibraryInventory Class
- Manages multiple Book objects
- Methods included:
  - add_book()
  - search_by_title()
  - search_by_isbn()
  - display_all()

### Exception Handling
The program handles:
- Issuing a book that is already issued
- Returning a book that is already available
- Searching for books that do not exist

## How to Run
Save the Python file and run:

python library_inventory.py

Sample test code is included at the bottom of the file to show how the system works.

## Sample Output

---- All Books ----
Harry Potter by J.K. Rowling | ISBN: 001 | Status: available
Python Programming by John Doe | ISBN: 002 | Status: available
Data Science Basics by Jane Smith | ISBN: 003 | Status: available

---- Search by Title: 'Python' ----
Python Programming by John Doe | ISBN: 002 | Status: available

---- Issuing Book: ISBN 001 ----
Harry Potter by J.K. Rowling | ISBN: 001 | Status: issued

---- Returning Book: ISBN 001 ----
Harry Potter by J.K. Rowling | ISBN: 001 | Status: available

## Learning Outcomes
- Understanding Python classes and objects
- Managing multiple objects
- Using methods and attributes effectively
- Applying basic exception handling
- Building a simple real-world simulation in Python