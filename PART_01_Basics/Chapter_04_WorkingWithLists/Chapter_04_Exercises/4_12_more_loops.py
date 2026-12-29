# 4-12. More Loops
# Start with foods.py from the book, and print each list with a for loop.

my_foods = ["pizza", "falafel", "carrot cake"]
friend_foods = my_foods[:]

my_foods.append("cannoli")
friend_foods.append("ice cream")

print("My favorite foods are:")
for food in my_foods:
    print(f"- {food}")

print("\nMy friend's favorite foods are:")
for food in friend_foods:
    print(f"- {food}")

# OUTPUT
# My favorite foods are:
# - pizza
# - falafel
# - carrot cake
# - cannoli
#
# My friend's favorite foods are:
# - pizza
# - falafel
# - carrot cake
# - ice cream
