# 4-11. My Pizzas, Your Pizzas
# Copy the pizza list from 4-1, and show that the two lists are separate.

pizzas = ["margherita", "pepperoni", "veggie"]
friend_pizzas = pizzas[:]  # [:] makes a copy of the whole list

pizzas.append("mushroom")
friend_pizzas.append("hawaiian")

print("My favorite pizzas are:")
for pizza in pizzas:
    print(f"- {pizza}")

print("\nMy friend's favorite pizzas are:")
for pizza in friend_pizzas:
    print(f"- {pizza}")

# OUTPUT
# My favorite pizzas are:
# - margherita
# - pepperoni
# - veggie
# - mushroom
#
# My friend's favorite pizzas are:
# - margherita
# - pepperoni
# - veggie
# - hawaiian
