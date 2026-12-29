# 4-4. One Million
# Make a list of the numbers from 1 to 1,000,000, and print them with a loop.
# This prints a million lines. Press Ctrl + C in the terminal to stop it.

numbers = list(range(1, 1_000_001))
for number in numbers:
    print(number)

# OUTPUT (shortened)
# 1
# 2
# 3
# ...
# 999999
# 1000000
