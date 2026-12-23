# Range - Making a Series of Numbers
# range() stops BEFORE the second number.
for value in range(1, 5):
    print(value)                      # 1, 2, 3, 4 (not 5)

for value in range(3):                # with one number, it starts at 0
    print(value)                      # 0, 1, 2

# Range - Making a List of Numbers
print(list(range(1, 6)))              # [1, 2, 3, 4, 5]
print(list(range(6)))                 # [0, 1, 2, 3, 4, 5]

# Range - Skipping Numbers (start, stop, step)
print(list(range(2, 11, 2)))          # [2, 4, 6, 8, 10]
print(list(range(0, 101, 25)))        # [0, 25, 50, 75, 100]

# Range - Counting Down
print(list(range(5, 0, -1)))          # [5, 4, 3, 2, 1]

# Range - Repeating Something
# Use _ when you don't need the number itself.
for _ in range(3):
    print("Practice!")                # printed 3 times

# Numbers - Squares, Step by Step
squares = []
for value in range(1, 11):
    square = value ** 2
    squares.append(square)
print(squares)                        # [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

# Numbers - Simple Statistics
digits = [1, 2, 3, 4, 5, 6, 7, 8, 9, 0]
print(min(digits))                    # 0
print(max(digits))                    # 9
print(sum(digits))                    # 45

# List Comprehensions - The Same Squares in One Line
# Pattern: new_list = [what_to_store for item in items]
squares = [value ** 2 for value in range(1, 11)]
print(squares)                        # [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

# List Comprehensions - With Text
names = ["ada", "grace", "alan"]
print([name.title() for name in names])   # ['Ada', 'Grace', 'Alan']
print([len(name) for name in names])      # [3, 5, 4]
