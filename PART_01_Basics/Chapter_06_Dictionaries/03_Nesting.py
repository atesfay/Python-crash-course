# Nesting - A List of Dictionaries
# Use this for many things that each have the same facts.
aliens = [
    {"color": "green", "points": 5},
    {"color": "yellow", "points": 10},
    {"color": "red", "points": 15},
]
for alien in aliens:
    print(f"{alien['color']}: {alien['points']}")     # green: 5, yellow: 10, red: 15

print(aliens[0]["color"])             # green (first alien, then its color)

# Nesting - Making Many Dictionaries with a Loop
aliens = []
for number in range(30):
    new_alien = {"color": "green", "points": 5}
    aliens.append(new_alien)
print(len(aliens))                    # 30

for alien in aliens[:3]:              # change only the first three
    alien["color"] = "yellow"
    alien["points"] = 10
print(aliens[2])                      # {'color': 'yellow', 'points': 10}
print(aliens[3])                      # {'color': 'green', 'points': 5}

# Nesting - A List Inside a Dictionary
# Use this when one key needs several values.
pizza = {
    "crust": "thick",
    "toppings": ["mushrooms", "extra cheese"],
}
print(f"You ordered a {pizza['crust']}-crust pizza with:")
for topping in pizza["toppings"]:
    print(f"- {topping}")

pizza["toppings"].append("olives")
print(pizza["toppings"])              # ['mushrooms', 'extra cheese', 'olives']
print(pizza["toppings"][0])           # mushrooms

# Nesting - Looping Through Lists Inside a Dictionary
languages = {
    "jen": ["python", "ruby"],
    "sarah": ["c"],
}
for name, choices in languages.items():
    print(f"{name.title()} knows {len(choices)}: {', '.join(choices)}")
# Jen knows 2: python, ruby
# Sarah knows 1: c

# Nesting - A Dictionary Inside a Dictionary
# Use this to look up a whole record by name.
users = {
    "aeinstein": {"first": "albert", "last": "einstein", "location": "princeton"},
    "mcurie": {"first": "marie", "last": "curie", "location": "paris"},
}
for username, info in users.items():
    full_name = f"{info['first']} {info['last']}"
    print(f"{username}: {full_name.title()}, {info['location'].title()}")
# aeinstein: Albert Einstein, Princeton
# mcurie: Marie Curie, Paris

print(users["mcurie"]["location"])    # paris
users["mcurie"]["location"] = "warsaw"
print(users["mcurie"]["location"])    # warsaw

# Nesting - Reading It Step by Step
# When a line looks confusing, split it into smaller steps.
user = users["aeinstein"]             # step 1: a dictionary
print(user["last"])                   # step 2: einstein
