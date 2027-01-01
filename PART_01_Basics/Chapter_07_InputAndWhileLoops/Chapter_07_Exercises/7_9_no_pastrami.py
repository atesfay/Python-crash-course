# 7-9. No Pastrami
# The deli has run out of pastrami, so remove every pastrami order first.

sandwich_orders = ["pastrami", "tuna", "pastrami", "cheese", "veggie", "pastrami"]
finished_sandwiches = []

print("Sorry, the deli has run out of pastrami.\n")
# remove() deletes only the first match, so repeat it until none are left.
while "pastrami" in sandwich_orders:
    sandwich_orders.remove("pastrami")

while sandwich_orders:
    sandwich = sandwich_orders.pop(0)
    print(f"I made your {sandwich} sandwich.")
    finished_sandwiches.append(sandwich)

print("\nFinished sandwiches:")
for sandwich in finished_sandwiches:
    print(f"- {sandwich}")

# OUTPUT
# Sorry, the deli has run out of pastrami.
#
# I made your tuna sandwich.
# I made your cheese sandwich.
# I made your veggie sandwich.
#
# Finished sandwiches:
# - tuna
# - cheese
# - veggie
