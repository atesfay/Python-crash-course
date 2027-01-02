# Complete examples that combine classes with what you already know.
# Guess what each part prints before you run the file.


# Example 1: Bank Account
# Uses: a default value, methods that check before they change something
print("--- 1. Bank Account ---")


class BankAccount:
    """A simple bank account."""

    def __init__(self, owner, balance=0):
        """Store the owner and the starting balance."""
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        """Add money to the account."""
        self.balance += amount

    def withdraw(self, amount):
        """Take money out, if there is enough."""
        if amount > self.balance:
            print("Not enough money.")
        else:
            self.balance -= amount


account = BankAccount("sara", 100)
account.deposit(50)
account.withdraw(30)
account.withdraw(500)                 # Not enough money.
print(account.balance)                # 120


# Example 2: To-Do List
# Uses: a list inside an object
print("\n--- 2. To-Do List ---")


class TodoList:
    """A list of tasks."""

    def __init__(self):
        """Start with no tasks."""
        self.tasks = []

    def add(self, task):
        """Add a task."""
        self.tasks.append(task)

    def finish(self, task):
        """Remove a task, if it is in the list."""
        if task in self.tasks:
            self.tasks.remove(task)
            print(f"Finished: {task}")
        else:
            print(f"Not found: {task}")


todo = TodoList()
todo.add("study python")
todo.add("buy milk")
todo.finish("buy milk")               # Finished: buy milk
todo.finish("sleep")                  # Not found: sleep
print(todo.tasks)                     # ['study python']


# Example 3: Shapes
# Uses: inheritance with super()
print("\n--- 3. Shapes ---")


class Rectangle:
    """A rectangle."""

    def __init__(self, width, height):
        """Store the size."""
        self.width = width
        self.height = height

    def area(self):
        """Return the area."""
        return self.width * self.height


class Square(Rectangle):
    """A rectangle with four equal sides."""

    def __init__(self, side):
        """A square only needs one size."""
        super().__init__(side, side)


print(Rectangle(4, 3).area())         # 12
print(Square(5).area())               # 25


# Example 4: Printing an Object
# Uses: __str__(), which tells print() what to show
print("\n--- 4. Books ---")


class Book:
    """A book."""

    def __init__(self, title, pages):
        """Store the facts about this book."""
        self.title = title
        self.pages = pages

    def __str__(self):
        """Return the text that print() shows."""
        return f"{self.title} ({self.pages} pages)"


print(Book("Python Basics", 300))     # Python Basics (300 pages)


# Example 5: Library
# Uses: objects that work together
print("\n--- 5. Library ---")


class Library:
    """A collection of books."""

    def __init__(self):
        """Start with no books."""
        self.books = []

    def add(self, book):
        """Add a Book object."""
        self.books.append(book)

    def long_books(self, pages):
        """Return the books with more than this many pages."""
        return [book for book in self.books if book.pages > pages]


library = Library()
library.add(Book("Short Stories", 120))
library.add(Book("World History", 800))
library.add(Book("Cooking", 350))
for book in library.long_books(300):
    print(book)                       # World History (800 pages), Cooking (350 pages)

# Practice: change the code above, then run it again
# 1. Example 1: add a method that prints the owner and the balance.
# 2. Example 1: stop deposit() from accepting a negative amount.
# 3. Example 2: add a method that prints every task with a number.
# 4. Example 3: add a perimeter() method to Rectangle. Does Square get it too?
# 5. Example 5: add a method that finds a book by its title.
