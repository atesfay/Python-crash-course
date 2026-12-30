# 5-7. Favorite Fruit
# Use five separate if statements to check a list of favorite fruits.

#list of favorite fruits
print("My favorite List of fruits are:")
favorite_fruits = ["bananas", "mangoes", "apples"]

if "bananas" in favorite_fruits:
    print("You really like bananas!")
if "mangoes" in favorite_fruits:
    print("You really like mangoes!")
if "apples" in favorite_fruits:
    print("You really like apples!")
if "oranges" in favorite_fruits:
    print("You really like oranges!")
if "strawberries" in favorite_fruits:
    print("You really like strawberries!")  


for fruit in favorite_fruits:
    if fruit == "bananas":
        print("You really like bananas!")
    elif fruit == "mangoes":
        print("You really like mangoes!")
    elif fruit == "apples":
        print("You really like apples!")
    elif fruit == "oranges":
        print("You really like oranges!")
    elif fruit == "strawberries":
        print("You really like strawberries!")

#tuple of favorite fruits
print("\nMy favorite Tuple of fruits are:")
favorite_fruits = ("bananas", "mangoes", "apples")
if "bananas" in favorite_fruits:
    print("You really like bananas!")
if "mangoes" in favorite_fruits:
    print("You really like mangoes!")
if "apples" in favorite_fruits:
    print("You really like apples!")
if "oranges" in favorite_fruits:
    print("You really like oranges!")
if "strawberries" in favorite_fruits:
    print("You really like strawberries!")

# These two are not in the list, so nothing is printed.
if "grapes" in favorite_fruits:
    print("You really like grapes!")
if "oranges" in favorite_fruits:
    print("You really like oranges!")

# OUTPUT
# You really like bananas!
# You really like mangoes!
# You really like apples!
