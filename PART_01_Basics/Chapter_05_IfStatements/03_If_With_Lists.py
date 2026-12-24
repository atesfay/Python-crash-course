# if with Lists - Checking for a Special Item
toppings = ["mushrooms", "green peppers", "extra cheese"]
for topping in toppings:
    if topping == "green peppers":
        print("Sorry, we are out of green peppers.")
    else:
        print(f"Adding {topping}.")
print("Your pizza is ready!")

# if with Lists - Checking That a List Is Not Empty
# An empty list counts as False. A list with items counts as True.
toppings = []
if toppings:
    print(f"You chose {len(toppings)} toppings.")
else:
    print("Are you sure you want a plain pizza?")     # printed

# if with Lists - Other Values That Count as False
print(bool([]))                       # False (empty list)
print(bool(""))                       # False (empty string)
print(bool(0))                        # False (zero)
print(bool("no"))                     # True (any text, even "no")

# if with Lists - Using Two Lists
available = ["mushrooms", "olives", "extra cheese"]
requested = ["mushrooms", "french fries", "extra cheese"]
for item in requested:
    if item in available:
        print(f"Adding {item}.")
    else:
        print(f"Sorry, we don't have {item}.")        # french fries

# if with Lists - Keeping Only Some Items
numbers = [4, 11, 8, 15, 20]
big_numbers = []
for number in numbers:
    if number > 10:
        big_numbers.append(number)
print(big_numbers)                    # [11, 15, 20]

# The same thing as a list comprehension
print([number for number in numbers if number > 10])  # [11, 15, 20]

# if with Lists - Counting Matches
even_count = 0
for number in numbers:
    if number % 2 == 0:
        even_count += 1
print(f"Even numbers: {even_count}")  # Even numbers: 3

# if with Lists - Stopping Early with break
# break leaves the loop at once (more about it in Chapter 7).
for number in numbers:
    if number > 10:
        print(f"First big number: {number}")          # First big number: 11
        break
