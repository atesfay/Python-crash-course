# Classes - What Is a Class?
# A class is a plan for making objects. An object (or "instance") is one real
# thing made from that plan. Class names use CapitalLetters, like Dog or MyCar.


class Dog:
    """A simple model of a dog."""

    def __init__(self, name, age):
        """Store the facts about this dog."""
        self.name = name
        self.age = age

    def sit(self):
        """Make the dog sit."""
        print(f"{self.name} is now sitting.")

    def roll_over(self):
        """Make the dog roll over."""
        print(f"{self.name} rolled over!")


# Classes - Making an Object
# Python runs __init__() for you. You never pass in self yourself.
my_dog = Dog("Willie", 6)

# Classes - Attributes (the facts an object stores; no brackets)
print(my_dog.name)                    # Willie
print(my_dog.age)                     # 6

# Classes - Methods (the things an object can do; with brackets)
# A method is a function inside a class.
my_dog.sit()                          # Willie is now sitting.
my_dog.roll_over()                    # Willie rolled over!

# Classes - Making Several Objects
# Each object keeps its own values.
your_dog = Dog("Lucy", 3)
print(your_dog.name)                  # Lucy
your_dog.sit()                        # Lucy is now sitting.
print(my_dog.name)                    # Willie (not changed)

# Classes - What Is self?
# self means "this object". When you write my_dog.sit(), self is my_dog.
#   self.name = name    stores a value in the object, so every method can use it
#   name                is only a normal variable inside __init__()

# Classes - Objects in a List
dogs = [my_dog, your_dog, Dog("Max", 1)]
for dog in dogs:
    print(f"{dog.name}: {dog.age}")   # Willie: 6, Lucy: 3, Max: 1

# Classes - Common Mistake: Forgetting an Argument
# try/except catches the error (you will learn more about it in Chapter 10).
try:
    Dog("Rex")
except TypeError as error:
    print(f"TypeError: {error}")      # says that 'age' is missing
