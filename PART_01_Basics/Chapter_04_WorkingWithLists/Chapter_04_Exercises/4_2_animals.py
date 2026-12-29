# 4-2. Animals
# Print a statement about each animal, then say what they have in common.

animals = ["dog", "cat", "rabbit"]

# First version: print only the name.
for animal in animals:
    print(animal)

# Modified version: print a statement with the name.
print()
for animal in animals:
    print(f"A {animal} would make a great pet.")

# Not indented, so it runs once, after the loop ends.
print("Any of these animals would make a great pet!")

# OUTPUT
# dog
# cat
# rabbit
#
# A dog would make a great pet.
# A cat would make a great pet.
# A rabbit would make a great pet.
# Any of these animals would make a great pet!
