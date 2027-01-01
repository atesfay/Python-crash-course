# Functions with Lists - Passing a List
def greet_users(names):
    """Greet each user in a list."""
    for name in names:
        print(f"Hello, {name.title()}!")

greet_users(["hannah", "ty", "margot"])          # 3 greetings

# Functions with Lists - A Function Can Change Your List
def finish_tasks(tasks, done):
    """Move every task from one list to the other."""
    while tasks:
        done.append(tasks.pop(0))

tasks = ["wash car", "buy milk"]
done = []
finish_tasks(tasks, done)
print(tasks)                          # [] (the original list changed)
print(done)                           # ['wash car', 'buy milk']

# Functions with Lists - Protecting Your List
# [:] sends a copy, so the function can't change the original.
tasks = ["wash car", "buy milk"]
done = []
finish_tasks(tasks[:], done)
print(tasks)                          # ['wash car', 'buy milk'] (not changed)
print(done)                           # ['wash car', 'buy milk']

# Functions with Lists - Returning a New List Instead
def double_all(numbers):
    """Return a new list with every number doubled."""
    return [number * 2 for number in numbers]

numbers = [1, 2, 3]
print(double_all(numbers))            # [2, 4, 6]
print(numbers)                        # [1, 2, 3] (not changed)

# Functions with Lists - Numbers and Text Are Different
# A function can't change a number or a string that you pass in.
def add_one(number):
    """Return the next number."""
    number += 1
    return number

count = 5
add_one(count)                        # the result is not saved
print(count)                          # 5
count = add_one(count)                # the result is saved
print(count)                          # 6

# Functions with Lists - One Job per Function
def average(numbers):
    """Return the average of a list of numbers."""
    return sum(numbers) / len(numbers)

def show_report(name, scores):
    """Print a student's average."""
    print(f"{name.title()}: {average(scores):.1f}")      # a function can call another

show_report("ana", [90, 80, 100])     # Ana: 90.0

# Functions with Lists - Never Use [] as a Default
# The same list is kept between calls. Use None, and make the list inside.
def add_item(item, items=None):
    """Add an item to a list, or to a new list if none is given."""
    if items is None:
        items = []
    items.append(item)
    return items

print(add_item("pen"))                # ['pen']
print(add_item("book"))               # ['book'] (a fresh list each time)
