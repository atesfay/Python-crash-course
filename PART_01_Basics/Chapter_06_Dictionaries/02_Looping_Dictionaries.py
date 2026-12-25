# Looping - Keys and Values Together with items()
languages = {
    "jen": "python",
    "sarah": "c",
    "edward": "ruby",
    "phil": "python",
}
for name, language in languages.items():
    print(f"{name.title()} likes {language.title()}.")   # 4 lines, starting with Jen likes Python.

# Looping - Keys Only
for name in languages.keys():
    print(name.title())               # Jen, Sarah, Edward, Phil

# Looping over the dictionary itself also gives the keys
for name in languages:
    print(name)                       # jen, sarah, edward, phil

# Looping - Values Only
for language in languages.values():
    print(language)                   # python, c, ruby, python

# Looping - Keys in Alphabetical Order
for name in sorted(languages):
    print(name)                       # edward, jen, phil, sarah

# Looping - Values Without Repeats
# set() keeps only one of each. A set has no fixed order, so sort it for printing.
print(sorted(set(languages.values())))        # ['c', 'python', 'ruby']

# Looping - Using if Inside the Loop
friends = ["phil", "sarah"]
for name in languages:
    if name in friends:
        print(f"Hi {name.title()}, I see you like {languages[name].title()}!")   # Sarah and Phil

# Looping - Adding Up the Values
cart = {"bread": 2, "milk": 1, "cheese": 5}
total = 0
for price in cart.values():
    total += price
print(total)                          # 8
print(sum(cart.values()))             # 8 (shorter)

# Looping - Sorting by Value
# key=cart.get means: compare the items by their price.
print(sorted(cart, key=cart.get))     # ['milk', 'bread', 'cheese'] (cheapest first)
print(max(cart, key=cart.get))        # cheese (the most expensive)

# Looping - Do Not Add or Remove Keys While Looping
# Python stops with a RuntimeError. Loop over a copy of the keys instead.
stock = {"pens": 0, "books": 4, "bags": 0}
for item in list(stock):
    if stock[item] == 0:
        del stock[item]
print(stock)                          # {'books': 4}

# Dictionary Comprehensions - Building a Dictionary in One Line
# Pattern: {key: value for item in items}
print({number: number ** 2 for number in range(1, 5)})   # {1: 1, 2: 4, 3: 9, 4: 16}
