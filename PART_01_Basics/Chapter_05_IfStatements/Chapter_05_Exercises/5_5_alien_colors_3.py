# 5-5. Alien Colors #3
# Green gives 5 points, yellow gives 10, and red gives 15.

# The loop runs the same test once for each color.
for alien_color in ["green", "yellow", "red"]:
    if alien_color == "green":
        points = 5
    elif alien_color == "yellow":
        points = 10
    else:
        points = 15
    print(f"The alien is {alien_color}. You just earned {points} points!")

# OUTPUT
# The alien is green. You just earned 5 points!
# The alien is yellow. You just earned 10 points!
# The alien is red. You just earned 15 points!
