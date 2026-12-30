# 5-3. Alien Colors #1
# Give the player 5 points if the alien is green.

# Version 1: the test is True, so the message is printed.
alien_color = "green"
if alien_color == "green":
    print("You just earned 5 points!")

# Version 2: the test is False, so nothing is printed.
alien_color = "red"
if alien_color == "green":
    print("You just earned 5 points!")

# OUTPUT
# You just earned 5 points!
