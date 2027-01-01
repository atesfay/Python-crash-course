# 8-3. T-Shirt
# Write a function that describes a shirt, and call it in two ways.

def make_shirt(size, message):
    """Describe the size of a shirt and the message on it."""
    print(f"This is a {size} T-shirt that says '{message}'.")

# Positional arguments: the order matters.
make_shirt("medium", "Hello World")

# Keyword arguments: the order does not matter.
make_shirt(message="Hello World", size="medium")

# OUTPUT
# This is a medium T-shirt that says 'Hello World'.
# This is a medium T-shirt that says 'Hello World'.
