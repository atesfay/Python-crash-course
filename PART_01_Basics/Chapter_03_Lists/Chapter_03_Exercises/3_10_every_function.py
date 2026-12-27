# 3-10. Every Function
# Use each list tool from Chapter 3 at least once, on a list of languages.

languages = ["Spanish", "Arabic", "Japanese"]
print(languages)

# Access items by position
print(f"First: {languages[0]}")
print(f"Last: {languages[-1]}")

# Change an item
languages[0] = "Italian"
print(f"\nChanged the first item: {languages}")

# Add items
languages.append("French")
print(f"append(): {languages}")
languages.insert(1, "Swahili")
print(f"insert(): {languages}")

# Remove items
del languages[0]
print(f"\ndel: {languages}")
last = languages.pop()
print(f"pop() removed {last}: {languages}")
first = languages.pop(0)
print(f"pop(0) removed {first}: {languages}")
languages.remove("Arabic")
print(f"remove(): {languages}")

# Add a few more, so there is something to sort
languages.append("Korean")
languages.append("English")
languages.append("Hindi")
print(f"\nNew list: {languages}")

# Organize the list
print(f"sorted(): {sorted(languages)}")
print(f"Not changed by sorted(): {languages}")
languages.reverse()
print(f"reverse(): {languages}")
languages.sort()
print(f"sort(): {languages}")
languages.sort(reverse=True)
print(f"sort(reverse=True): {languages}")

# Count the items
print(f"\nThere are {len(languages)} languages in the list.")

# OUTPUT
# ['Spanish', 'Arabic', 'Japanese']
# First: Spanish
# Last: Japanese
#
# Changed the first item: ['Italian', 'Arabic', 'Japanese']
# append(): ['Italian', 'Arabic', 'Japanese', 'French']
# insert(): ['Italian', 'Swahili', 'Arabic', 'Japanese', 'French']
#
# del: ['Swahili', 'Arabic', 'Japanese', 'French']
# pop() removed French: ['Swahili', 'Arabic', 'Japanese']
# pop(0) removed Swahili: ['Arabic', 'Japanese']
# remove(): ['Japanese']
#
# New list: ['Japanese', 'Korean', 'English', 'Hindi']
# sorted(): ['English', 'Hindi', 'Japanese', 'Korean']
# Not changed by sorted(): ['Japanese', 'Korean', 'English', 'Hindi']
# reverse(): ['Hindi', 'English', 'Korean', 'Japanese']
# sort(): ['English', 'Hindi', 'Japanese', 'Korean']
# sort(reverse=True): ['Korean', 'Japanese', 'Hindi', 'English']
#
# There are 4 languages in the list.
