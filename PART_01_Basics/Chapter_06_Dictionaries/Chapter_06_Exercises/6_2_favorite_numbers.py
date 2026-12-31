# 6-2. Favorite Numbers
# Store five people's favorite numbers, and print each one.

favorite_numbers = {
    "sara": 7,
    "omar": 12,
    "lina": 3,
    "ben": 42,
    "yuki": 8,
}

print(f"Sara's favorite number is {favorite_numbers['sara']}.")
print(f"Omar's favorite number is {favorite_numbers['omar']}.")
print(f"Lina's favorite number is {favorite_numbers['lina']}.")
print(f"Ben's favorite number is {favorite_numbers['ben']}.")
print(f"Yuki's favorite number is {favorite_numbers['yuki']}.")

# OUTPUT
# Sara's favorite number is 7.
# Omar's favorite number is 12.
# Lina's favorite number is 3.
# Ben's favorite number is 42.
# Yuki's favorite number is 8.

# For loop version
print("\nUsing a for loop to print favorite numbers:")
for name, number in favorite_numbers.items():
    print(f"{name.title()}'s favorite number is {number}.")

# OUTPUT
# Using a for loop to print favorite numbers:
# Sara's favorite number is 7.
# Omar's favorite number is 12.
# Lina's favorite number is 3.
# Ben's favorite number is 42.
# Yuki's favorite number is 8.

