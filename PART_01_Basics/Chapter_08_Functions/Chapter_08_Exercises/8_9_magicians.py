# 8-9. Magicians
# Pass a list of magicians to a function that prints each name.

def show_magicians(magicians):
    """Print the name of each magician."""
    for magician in magicians:
        print(magician.title())

names = ["alice", "david", "carolina"]
show_magicians(names)

# OUTPUT
# Alice
# David
# Carolina
