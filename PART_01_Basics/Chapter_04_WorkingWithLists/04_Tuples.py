# Tuples - A List That Cannot Change
# Use round brackets for values that should stay the same.
dimensions = (200, 50)
print(dimensions[0])                  # 200
print(dimensions[1])                  # 50
print(len(dimensions))                # 2

# Tuples - Trying to Change One Causes an Error
# try/except catches the error (you will learn more about it in a later chapter).
try:
    dimensions[0] = 250
except TypeError as error:
    print(f"TypeError: {error}")      # TypeError: 'tuple' object does not support item assignment

# Tuples - Replacing the Whole Tuple Is Allowed
dimensions = (400, 100)
print(dimensions)                     # (400, 100)

# Tuples - Looping
for dimension in dimensions:
    print(dimension)                  # 400, 100 (one per line)

# Tuples - A Tuple with One Item Needs a Comma
print(type((5)))                      # <class 'int'> (just a number in brackets)
print(type((5,)))                     # <class 'tuple'>

# Tuples - Unpacking into Variables
width, height = dimensions
print(f"{width} wide, {height} high") # 400 wide, 100 high

# Tuples - Converting To and From a List
colors = ("red", "green")
color_list = list(colors)
color_list.append("blue")
colors = tuple(color_list)
print(colors)                         # ('red', 'green', 'blue')

# List or tuple?
#   The items will change (tasks, scores, guests)  -> list  [ ]
#   The items stay fixed (days, sizes, positions)  -> tuple ( )
