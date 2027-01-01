# 7-2. Restaurant Seating
# Ask how many people are in the group. More than eight have to wait.

group_size = int(input("How many people are in your dinner group? "))

if group_size > 8:
    print("I'm sorry, you'll have to wait for a table.")
else:
    print("Your table is ready.")

# OUTPUT (example 1)
# How many people are in your dinner group? 10
# I'm sorry, you'll have to wait for a table.

# OUTPUT (example 2)
# How many people are in your dinner group? 8
# Your table is ready.
