# 8-10. Great Magicians
# Write a function that changes the list by adding 'the Great' to each name.


def show_magicians(magicians):
    """Print the name of each magician."""
    for magician in magicians:
        print(magician.title())


def make_great(magicians):
    """Add 'the Great' to every name in the list."""
    # Use each position (0, 1, 2) to replace the name stored there.
    for index in range(len(magicians)):
        magicians[index] = f"{magicians[index]} the great"


names = ["alice", "david", "carolina"]
make_great(names)

# The function changed the original list.
show_magicians(names)

# OUTPUT
# Alice The Great
# David The Great
# Carolina The Great
