# 8-4. Large Shirts
# Change 8-3 so that shirts are large and say 'I love Python' by default.

def make_shirt(size="large", message="I love Python"):
    """Describe the size of a shirt and the message on it."""
    print(f"This is a {size} T-shirt that says '{message}'.")

# A large shirt with the default message
make_shirt()

# A medium shirt with the default message
make_shirt("medium")

# A shirt with a different message
make_shirt("small", "Code every day")

# To skip size and change only the message, name the argument.
make_shirt(message="Hello World")

# OUTPUT
# This is a large T-shirt that says 'I love Python'.
# This is a medium T-shirt that says 'I love Python'.
# This is a small T-shirt that says 'Code every day'.
# This is a large T-shirt that says 'Hello World'.
