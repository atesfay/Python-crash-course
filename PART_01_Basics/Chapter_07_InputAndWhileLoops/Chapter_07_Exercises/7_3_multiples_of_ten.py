# 7-3. Multiples of Ten
# Ask for a number, and say whether it is a multiple of 10.

number = int(input("Enter a whole number: "))

# A multiple of 10 leaves no remainder when you divide it by 10.
if number % 10 == 0:
    print(f"{number} is a multiple of 10.")
else:
    print(f"{number} is not a multiple of 10.")

# OUTPUT (example 1)
# Enter a whole number: 40
# 40 is a multiple of 10.

# OUTPUT (example 2)
# Enter a whole number: 37
# 37 is not a multiple of 10.
