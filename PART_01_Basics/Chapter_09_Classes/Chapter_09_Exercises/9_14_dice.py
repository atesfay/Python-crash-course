# 9-14. Dice
# Make a class for a die with any number of sides, and roll three dice.

from random import randint


class Die:
    """A die that you can roll."""

    def __init__(self, sides=6):
        """Store the number of sides. A normal die has 6."""
        self.sides = sides

    def roll_die(self):
        """Print a random number from 1 to the number of sides."""
        print(randint(1, self.sides), end=" ")  # stay on the same line


# One class, three different dice
for die in [Die(), Die(10), Die(20)]:
    print(f"{die.sides}-sided die:")
    for _ in range(10):
        die.roll_die()
    print("\n")

# OUTPUT (example: your numbers will be different)
# 6-sided die:
# 4 6 2 5 3 3 2 2 2 2
#
# 10-sided die:
# 3 5 7 7 2 7 1 2 4 5
#
# 20-sided die:
# 13 2 10 5 19 17 13 3 4 13
