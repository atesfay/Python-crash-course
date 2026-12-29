# 4-8. Cubes
# Make a list of the first 10 cubes, and print each one.

cubes = []
for number in range(1, 11):
    cubes.append(number ** 3)

for cube in cubes:
    print(cube)

# OUTPUT
# 1
# 8
# 27
# 64
# 125
# 216
# 343
# 512
# 729
# 1000
