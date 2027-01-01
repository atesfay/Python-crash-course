# 8-11. Unchanged Magicians
# Send make_great() a copy, so that the original list stays the same.


def show_magicians(magicians):
    """Print the name of each magician."""
    for magician in magicians:
        print(magician.title())


def make_great(magicians):
    """Add 'the Great' to every name, and return the list."""
    for index in range(len(magicians)):
        magicians[index] = f"{magicians[index]} the great"
    return magicians


names = ["alice", "david", "carolina"]
great_names = make_great(names[:])  # [:] sends a copy of the list

print("Original list:")
show_magicians(names)

print("\nGreat list:")
show_magicians(great_names)

# OUTPUT
# Original list:
# Alice
# David
# Carolina
#
# Great list:
# Alice The Great
# David The Great
# Carolina The Great
