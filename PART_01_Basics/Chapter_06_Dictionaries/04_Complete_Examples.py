# Complete examples that combine dictionaries, lists, loops and if statements.
# Guess what each part prints before you run the file.

# Example 1: Phone Book
# Uses: get with a default
print("--- 1. Phone Book ---")
phone_book = {"sara": "555-0101", "omar": "555-0102"}
phone_book["lina"] = "555-0103"
for name in ["omar", "zoe"]:
    number = phone_book.get(name, "not found")
    print(f"{name.title()}: {number}")        # Omar: 555-0102, Zoe: not found

# Example 2: Counting Words
# Uses: get to start each count at 0
print("\n--- 2. Word Count ---")
text = "the cat and the dog and the bird"
counts = {}
for word in text.split():
    counts[word] = counts.get(word, 0) + 1
print(counts)                                 # {'the': 3, 'cat': 1, 'and': 2, 'dog': 1, 'bird': 1}
print(f"Most common: {max(counts, key=counts.get)}")   # Most common: the

# Example 3: Shopping Cart
# Uses: two dictionaries with the same keys
print("\n--- 3. Cart ---")
prices = {"apple": 0.50, "bread": 2.25, "milk": 1.50}
cart = {"apple": 4, "milk": 2}
total = 0
for item, quantity in cart.items():
    cost = prices[item] * quantity
    total += cost
    print(f"{quantity} x {item} = ${cost:.2f}")
print(f"Total: ${total:.2f}")                 # Total: $5.00

# Example 4: Store Stock
# Uses: if-elif-else, updating values
print("\n--- 4. Stock ---")
stock = {"pens": 10, "books": 2}
orders = [("pens", 3), ("books", 5), ("lamps", 1)]     # a list of tuples
for item, quantity in orders:
    if item not in stock:
        print(f"We don't sell {item}.")       # lamps
    elif stock[item] < quantity:
        print(f"Not enough {item}.")          # books
    else:
        stock[item] -= quantity
        print(f"Sold {quantity} {item}.")     # Sold 3 pens.
print(stock)                                  # {'pens': 7, 'books': 2}

# Example 5: Student Averages
# Uses: a list inside a dictionary
print("\n--- 5. Averages ---")
grades = {"ana": [90, 80, 100], "ben": [60, 75]}
for student, scores in grades.items():
    average = sum(scores) / len(scores)
    print(f"{student.title()}: {average:.1f}")         # Ana: 90.0, Ben: 67.5

# Example 6: Movie List
# Uses: a list of dictionaries, filtering
print("\n--- 6. Movies ---")
movies = [
    {"title": "Up", "year": 2009, "rating": 8.3},
    {"title": "Cars", "year": 2006, "rating": 7.3},
    {"title": "Coco", "year": 2017, "rating": 8.4},
]
for movie in movies:
    if movie["rating"] > 8:
        print(f"{movie['title']} ({movie['year']})")   # Up (2009), Coco (2017)

# Example 7: Grouping by First Letter
# Uses: building lists inside a dictionary
print("\n--- 7. Groups ---")
groups = {}
for name in ["ana", "ben", "amy", "bob", "cy"]:
    letter = name[0]
    if letter not in groups:
        groups[letter] = []                   # first name with this letter
    groups[letter].append(name)
print(groups)                                 # {'a': ['ana', 'amy'], 'b': ['ben', 'bob'], 'c': ['cy']}

# Example 8: Simple Translator
# Uses: get, building a new list
print("\n--- 8. Translator ---")
spanish = {"hello": "hola", "friend": "amigo"}
translated = []
for word in "hello my friend".split():
    translated.append(spanish.get(word, word))         # keep the word if it is unknown
print(" ".join(translated))                   # hola my amigo

# Example 9: Contacts
# Uses: a dictionary inside a dictionary, get for missing facts
print("\n--- 9. Contacts ---")
contacts = {
    "sara": {"city": "rome", "email": "sara@example.com"},
    "omar": {"city": "cairo"},
}
for name, info in contacts.items():
    email = info.get("email", "no email")
    print(f"{name.title()}, {info['city'].title()}: {email}")
# Sara, Rome: sara@example.com
# Omar, Cairo: no email

# Practice: change the code above, then run it again
# 1. Example 1: change Sara's number, then print it.
# 2. Example 2: count the letters in "banana" instead of words.
# 3. Example 3: add bread to the cart. Do you need to change the loop?
# 4. Example 6: print only the movies made before 2010.
# 5. Example 9: replace info.get("email", "no email") with info["email"].
#    What happens, and why?
