# 6-10. Favorite Numbers 2
# Change 6-2 so that each person can have more than one favorite number.

favorite_numbers = {
    "sara": [7, 21],
    "omar": [12],
    "lina": [3, 9, 27],
    "ben": [42, 100],
    "yuki": [8],
}

for name, numbers in favorite_numbers.items():
    print(f"\n{name.title()}'s favorite numbers are:")
    for number in numbers:
        print(f"- {number}")

# OUTPUT
#
# Sara's favorite numbers are:
# - 7
# - 21
#
# Omar's favorite numbers are:
# - 12
#
# Lina's favorite numbers are:
# - 3
# - 9
# - 27
#
# Ben's favorite numbers are:
# - 42
# - 100
#
# Yuki's favorite numbers are:
# - 8
