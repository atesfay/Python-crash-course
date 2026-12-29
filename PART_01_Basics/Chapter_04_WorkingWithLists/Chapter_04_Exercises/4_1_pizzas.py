# 4-1. Pizzas
# Use a for loop to print a sentence about each pizza in a list.

pizzas = ["margherita", "pepperoni", "veggie"]

# First version: print only the name.
for pizza in pizzas:
    print(pizza)

# Modified version: print a sentence with the name.
print()
for pizza in pizzas:
    print(f"I like {pizza} pizza.")

# Not indented, so it runs once, after the loop ends.
print("I really love pizza!")

# OUTPUT
# margherita
# pepperoni
# veggie
#
# I like margherita pizza.
# I like pepperoni pizza.
# I like veggie pizza.
# I really love pizza!
