# 7-8. Deli
# Make each sandwich, and move it from the orders to the finished list.

sandwich_orders = ["tuna", "cheese", "veggie"]
finished_sandwiches = []

while sandwich_orders:
    sandwich = sandwich_orders.pop(0)  # take the oldest order first
    print(f"I made your {sandwich} sandwich.")
    finished_sandwiches.append(sandwich)

print("\nFinished sandwiches:")
for sandwich in finished_sandwiches:
    print(f"- {sandwich}")

# OUTPUT
# I made your tuna sandwich.
# I made your cheese sandwich.
# I made your veggie sandwich.
#
# Finished sandwiches:
# - tuna
# - cheese
# - veggie
