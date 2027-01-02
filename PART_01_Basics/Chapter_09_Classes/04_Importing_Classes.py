# Importing - Using Classes from Another File
# This file uses the classes in animals.py, which is in the same folder.
# Imports normally go at the top of a file. Here they are next to each example.

# Importing - One Class
from animals import Cat

luna = Cat("Luna")
luna.speak()                          # Luna says meow.

# Importing - Several Classes
from animals import Animal, Cat

Animal("Rex").speak()                 # Rex makes a sound.

# Importing - The Whole Module
import animals

milo = animals.Cat("Milo")
milo.speak()                          # Milo says meow.

# Importing - Classes That Come with Python
# Python includes a standard library: modules that are ready to use.
from datetime import date

new_year = date(2030, 1, 1)
print(new_year.year)                  # 2030 (an attribute)
print(new_year.strftime("%A"))        # Tuesday (a method)

from collections import Counter

letters = Counter("banana")
print(letters["a"])                   # 3
print(letters.most_common(1))         # [('a', 3)]

# You have been using classes all along: strings, lists and dictionaries are
# objects too. That is why you write "hello".upper() and my_list.append(5).
print(type("hello"))                  # <class 'str'>
print(type([1, 2]))                   # <class 'list'>

# Style for Classes
#   Class names:  CapitalLetters       ElectricCar
#   File names:   lowercase            electric_car.py
#   Objects:      lowercase            my_electric_car
