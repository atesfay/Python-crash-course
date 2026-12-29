# 4-13. Buffet
# Store a menu in a tuple, show that it can't be changed, then replace it.

foods = ("rice", "soup", "salad", "chicken", "bread")
print("Original menu:")
for food in foods:
    print(f"- {food}")

# Python rejects this line, because a tuple can't be changed.
# foods[0] = "pasta"
#
# TypeError: 'tuple' object does not support item assignment

# Replacing the whole tuple is allowed. Two foods are different.
foods = ("pasta", "soup", "salad", "fish", "bread")
print("\nRevised menu:")
for food in foods:
    print(f"- {food}")

# OUTPUT
# Original menu:
# - rice
# - soup
# - salad
# - chicken
# - bread
#
# Revised menu:
# - pasta
# - soup
# - salad
# - fish
# - bread
