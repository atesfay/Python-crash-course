# Dictionaries - What Is a Dictionary?
# A dictionary stores pairs: a key and its value, inside curly braces.
# A list finds items by position. A dictionary finds values by key.
alien = {"color": "green", "points": 5}
print(alien)                          # {'color': 'green', 'points': 5}

# Dictionaries - Accessing a Value
print(alien["color"])                 # green
print(alien["points"])                # 5
print(f"You just earned {alien['points']} points!")   # You just earned 5 points!

# Dictionaries - Adding New Pairs
alien["x_position"] = 0
alien["y_position"] = 25
print(alien)                          # {'color': 'green', 'points': 5, 'x_position': 0, 'y_position': 25}

# Dictionaries - Changing a Value (same syntax as adding)
alien["color"] = "yellow"             # the key exists, so its value is replaced
print(alien["color"])                 # yellow
alien["points"] += 10
print(alien["points"])                # 15

# Dictionaries - Removing Pairs
del alien["x_position"]               # del: remove the pair
print(alien)                          # {'color': 'yellow', 'points': 15, 'y_position': 25}
y = alien.pop("y_position")           # pop(): remove the pair and keep its value
print(y)                              # 25
print(alien)                          # {'color': 'yellow', 'points': 15}

# Dictionaries - Starting Empty and Building Up
book = {}
book["title"] = "Python Crash Course"
book["pages"] = 560
print(book)                           # {'title': 'Python Crash Course', 'pages': 560}

# Dictionaries - Length
print(len(book))                      # 2 (number of pairs)

# Dictionaries - A Long Dictionary on Several Lines
languages = {
    "jen": "python",
    "sarah": "c",
    "edward": "ruby",
    "phil": "python",                 # a comma after the last pair is fine
}
print(f"Sarah's favorite language is {languages['sarah'].title()}.")   # Sarah's favorite language is C.

# Dictionaries - Checking If a Key Exists
# "in" looks at the keys, not the values.
print("jen" in languages)             # True
print("python" in languages)          # False (python is a value)
print("python" in languages.values()) # True

# Dictionaries - Missing Keys Cause a KeyError
# try/except catches the error (you will learn more about it in a later chapter).
try:
    print(languages["maria"])
except KeyError as error:
    print(f"KeyError: {error}")       # KeyError: 'maria'

# Dictionaries - get() Is Safer
# get() returns None, or your own default, when the key is missing.
print(languages.get("maria"))                 # None
print(languages.get("maria", "no answer"))    # no answer
print(languages.get("jen", "no answer"))      # python

# Dictionaries - Each Key Appears Only Once
# If you repeat a key, the last value wins.
prices = {"apple": 1, "apple": 2}
print(prices)                         # {'apple': 2}

# List or dictionary?
#   Many items of the same kind, in order  -> list        ["ada", "alan"]
#   Facts about one thing, or lookup by name -> dictionary {"name": "ada"}
