# 4-10. Slices
# Start with the cubes from 4-9, and print three parts of the list.

cubes = [number ** 3 for number in range(1, 11)]
print(cubes)

print("\nThe first three items in the list are:")
print(cubes[:3])

print("\nThree items from the middle of the list are:")
print(cubes[4:7])  # positions 4, 5 and 6

print("\nThe last three items in the list are:")
print(cubes[-3:])

# OUTPUT
# [1, 8, 27, 64, 125, 216, 343, 512, 729, 1000]
#
# The first three items in the list are:
# [1, 8, 27]
#
# Three items from the middle of the list are:
# [125, 216, 343]
#
# The last three items in the list are:
# [512, 729, 1000]
