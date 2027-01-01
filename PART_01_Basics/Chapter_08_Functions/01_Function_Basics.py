# Functions - What Is a Function?
# A function is a named block of code. Write it once, and use it many times.
def greet():
    """Print a simple greeting."""    # a docstring: says what the function does
    print("Hello!")

greet()                               # Hello! (the code runs only when you call it)
greet()                               # Hello!

# Functions - Passing Information In
# username is a parameter (the name). "sara" is an argument (the value).
def greet_user(username):
    """Greet a user by name."""
    print(f"Hello, {username.title()}!")

greet_user("sara")                    # Hello, Sara!
greet_user("omar")                    # Hello, Omar!

# Functions - Positional Arguments (the order matters)
def describe_pet(animal, name):
    """Describe a pet."""
    print(f"{name.title()} is a {animal}.")

describe_pet("hamster", "harry")      # Harry is a hamster.
describe_pet("harry", "hamster")      # Hamster is a harry. (wrong order!)

# Functions - Keyword Arguments (the order does not matter)
describe_pet(name="harry", animal="hamster")   # Harry is a hamster.

# Functions - Default Values
# Parameters with a default must come last.
def describe_animal(name, animal="dog"):
    """Describe a pet, which is a dog unless you say otherwise."""
    print(f"{name.title()} is a {animal}.")

describe_animal("willie")             # Willie is a dog.
describe_animal("luna", "cat")        # Luna is a cat.

# Functions - Forgetting an Argument
# try/except catches the error (you will learn more about it in Chapter 10).
try:
    greet_user()
except TypeError as error:
    print(f"TypeError: {error}")      # says that 'username' is missing

# Functions - Variables Inside a Function Stay Inside
def set_color():
    """Make a local variable."""
    color = "red"
    print(f"Inside: {color}")

color = "blue"
set_color()                           # Inside: red
print(f"Outside: {color}")            # Outside: blue (not changed)
