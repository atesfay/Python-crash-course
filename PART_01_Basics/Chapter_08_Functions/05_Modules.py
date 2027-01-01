# Modules - What Is a Module?
# A module is a .py file with code that other files can use.
# This file uses the functions in shapes.py, which is in the same folder.
# Imports normally go at the top of a file. Here they are next to each example.

# Modules - Importing a Whole Module (the clearest way)
import shapes

print(shapes.area(4, 3))              # 12
print(shapes.perimeter(4, 3))         # 14

# Modules - Importing One Function
from shapes import area

print(area(5, 2))                     # 10 (no "shapes." needed)

# Modules - Giving a Function a Short Name with as
from shapes import perimeter as around

print(around(5, 2))                   # 14

# Modules - Giving a Module a Short Name
import shapes as s

print(s.area(10, 10))                 # 100

# Modules - Importing Everything (avoid this)
#     from shapes import *
# It can replace your own functions that have the same name, without warning.

# Modules - Python Comes with Many Modules
import math
from random import choice, randint

print(math.sqrt(49))                  # 7.0
print(randint(1, 6))                  # a random number from 1 to 6
print(choice(["red", "green", "blue"]))          # a random color

# Modules - File Names Matter
# A module's name can't start with a number or contain spaces or dashes.
#     import shapes        works
#     import 05_Modules    SyntaxError
