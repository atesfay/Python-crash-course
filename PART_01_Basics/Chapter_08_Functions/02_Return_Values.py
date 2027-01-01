# Return - Giving a Value Back
# return sends a result to the line that called the function.
def add(a, b):
    """Return the sum of two numbers."""
    return a + b

result = add(2, 3)
print(result)                         # 5
print(add(10, 5) * 2)                 # 30 (you can use the result right away)

# Return - print or return?
# print shows a value on the screen. return gives it back, so you can use it.
def add_and_print(a, b):
    """Print the sum, but return nothing."""
    print(a + b)

result = add_and_print(2, 3)          # 5 (printed by the function)
print(result)                         # None (nothing was returned)

# Return - Working with Text
def full_name(first, last):
    """Return a neatly formatted full name."""
    return f"{first} {last}".title()

musician = full_name("jimi", "hendrix")
print(musician)                       # Jimi Hendrix

# Return - An Optional Argument
# An empty string counts as False, so the middle name can be left out.
def formatted_name(first, last, middle=""):
    """Return a full name, with a middle name if there is one."""
    if middle:
        name = f"{first} {middle} {last}"
    else:
        name = f"{first} {last}"
    return name.title()

print(formatted_name("jimi", "hendrix"))         # Jimi Hendrix
print(formatted_name("john", "hooker", "lee"))   # John Lee Hooker

# Return - The Function Ends at return
def check_age(age):
    """Return a message about voting."""
    if age >= 18:
        return "You can vote."
    return "You are too young to vote."          # reached only if age is under 18

print(check_age(20))                  # You can vote.
print(check_age(15))                  # You are too young to vote.

# Return - True or False
def is_even(number):
    """Return True if the number is even."""
    return number % 2 == 0

print(is_even(4))                     # True
if not is_even(7):
    print("7 is odd.")                # 7 is odd.

# Return - A Dictionary
# None is a default that means "no value".
def build_person(first, last, age=None):
    """Return a dictionary of facts about a person."""
    person = {"first": first, "last": last}
    if age is not None:
        person["age"] = age
    return person

print(build_person("jimi", "hendrix"))           # {'first': 'jimi', 'last': 'hendrix'}
print(build_person("jimi", "hendrix", age=27))   # {'first': 'jimi', 'last': 'hendrix', 'age': 27}

# Return - Two Values at Once
def smallest_and_largest(numbers):
    """Return the smallest and the largest number."""
    return min(numbers), max(numbers)

low, high = smallest_and_largest([4, 9, 2])
print(low, high)                      # 2 9
