# 8-12. Sandwiches
# Write a function that accepts any number of sandwich items.

def make_sandwich(*items):
    """List the items on a sandwich."""
    print("\nMaking a sandwich with:")
    for item in items:
        print(f"- {item}")

# The * lets each call use a different number of arguments.
make_sandwich("cheese")
make_sandwich("turkey", "lettuce")
make_sandwich("tuna", "onion", "tomato", "olives")

# OUTPUT
#
# Making a sandwich with:
# - cheese
#
# Making a sandwich with:
# - turkey
# - lettuce
#
# Making a sandwich with:
# - tuna
# - onion
# - tomato
# - olives
