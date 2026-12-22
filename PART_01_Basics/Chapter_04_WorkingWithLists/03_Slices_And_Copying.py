# Slices - Working with Part of a List
# Pattern: items[start:stop]. The stop position is not included.
players = ["charles", "martina", "michael", "florence", "eli"]
print(players[0:3])                   # ['charles', 'martina', 'michael']
print(players[1:4])                   # ['martina', 'michael', 'florence']
print(players[:2])                    # ['charles', 'martina'] (from the start)
print(players[3:])                    # ['florence', 'eli'] (to the end)
print(players[-2:])                   # ['florence', 'eli'] (last two)
print(players[:-1])                   # ['charles', 'martina', 'michael', 'florence'] (all but the last)
print(players[::2])                   # ['charles', 'michael', 'eli'] (every second item)
print(players[::-1])                  # ['eli', 'florence', 'michael', 'martina', 'charles'] (reversed)

# Slices - The Original List Does Not Change
print(len(players))                   # 5

# Slices - No IndexError
# players[10] would cause an error, but a slice just returns what exists.
print(players[3:10])                  # ['florence', 'eli']
print(players[10:])                   # []

# Slices - Looping Through a Slice
print("Here are the first three players:")
for player in players[:3]:
    print(player.title())             # Charles, Martina, Michael

# Copying - A Slice of Everything Makes a Copy
my_foods = ["rice", "falafel", "cake"]
friend_foods = my_foods[:]            # same result as my_foods.copy()
my_foods.append("soup")
friend_foods.append("ice cream")
print(my_foods)                       # ['rice', 'falafel', 'cake', 'soup']
print(friend_foods)                   # ['rice', 'falafel', 'cake', 'ice cream']

# Copying - Without the Slice, There Is Only One List
my_foods = ["rice", "falafel", "cake"]
friend_foods = my_foods               # not a copy: two names for one list
friend_foods.append("ice cream")
print(my_foods)                       # ['rice', 'falafel', 'cake', 'ice cream'] (this changed too!)

# Slices - Changing Several Items at Once
letters = ["a", "b", "c", "d"]
letters[1:3] = ["X", "Y"]
print(letters)                        # ['a', 'X', 'Y', 'd']
