# 3-11. Intentional Error
# Cause an IndexError on purpose, then correct it.

names = ["Sara", "Omar", "Lina"]

# This line caused the error. There are 3 names, so the positions are 0, 1 and 2.
# print(names[3])
#
# IndexError: list index out of range

# Corrected: the third name is at position 2.
print(names[2])

# -1 always gives the last item, however long the list is.
print(names[-1])

# OUTPUT
# Lina
# Lina
