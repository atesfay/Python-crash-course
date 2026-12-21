message = "Hello Python world!"
print(message)

message = "Hello Python Crash Course world!"
print(message)

message = "Hello Python Crash Course reader!"
print(message)


# Strings
name = "ada lovelace"
print(name.title())

# Strings - Changing Case in a String with Methods
name = "Ada Lovelace"
print(name.upper())
print(name.lower())

#Strings - Combining or Concatenating Strings

first_name = "John"
last_name = "Smith"
full_name = first_name + " " + last_name

print(full_name)

print("Hello, " + full_name.title() + "!")

message = "Hello, " + full_name.title() + "!"
print(message)

# StringsAdding Whitespace to Strings with Tabs or Newlines

print("Python")
print("\tPython")                              # \t adds a tab
print("Languages:\nPython\nC\nJavaScript")     # \n starts a new line
print("Languages:\n\tPython\n\tC\n\tJavaScript")

# Strings - Stripping Whitespace
favorite_language = "  python  "
print("[" + favorite_language.rstrip() + "]")  # right side:  [  python]
print("[" + favorite_language.lstrip() + "]")  # left side:   [python  ]
print("[" + favorite_language.strip() + "]")   # both sides:  [python]

# Methods return a NEW string. To keep the result, assign it to a variable.
favorite_language = favorite_language.strip()
print(favorite_language)

# Strings - Quotes Inside Strings
print("Python's community is friendly.")       # apostrophe: use double quotes
print('She said, "I love Python!"')            # double quotes: use single quotes
print('It\'s also possible to escape quotes.') # \' is a literal apostrophe

# Strings - Multi-line Strings
poem = """Roses are red,
Violets are blue."""
print(poem)

# Strings - f-strings (the modern way to combine strings and variables)
first_name = "ada"
last_name = "lovelace"
full_name = f"{first_name} {last_name}"
print(f"Hello, {full_name.title()}!")

# f-strings also accept numbers; with + you would need str(age)
age = 36
print(f"{first_name.title()} is {age} years old.")
print(first_name.title() + " is " + str(age) + " years old.")

price = 1234.5
print(f"Price: ${price:,.2f}")                 # Price: $1,234.50

# Strings - Length and Repetition
language = "Python"
print(len(language))                           # 6
print("-" * 20)

# Strings - Indexing (counting starts at 0)
print(language[0])                             # P (first character)
print(language[-1])                            # n (last character)

# Strings - Slicing [start:stop:step] (stop is not included)
print(language[0:3])                           # Pyt
print(language[3:])                            # hon
print(language[::-1])                          # nohtyP (reversed)

# Strings - Strings Cannot Be Changed in Place (they are immutable)
# language[0] = "J"                            # TypeError if you uncomment this
new_language = "J" + language[1:]
print(new_language)                            # Jython

# Strings - Searching
sentence = "Python is fun, and Python is powerful"
print("fun" in sentence)                       # True
print(sentence.startswith("Python"))           # True
print(sentence.endswith("fun"))                # False
print(sentence.count("Python"))                # 2
print(sentence.find("fun"))                    # 10 (index of first match)
print(sentence.find("Java"))                   # -1 (not found)

# Strings - Replacing Text
print(sentence.replace("Python", "Coding"))

# Strings - Removing a Prefix or Suffix (Python 3.9+)
print("https://python.org".removeprefix("https://"))  # python.org
print("notes.txt".removesuffix(".txt"))               # notes

# Strings - Splitting and Joining
fruits = "apple,banana,cherry".split(",")
print(fruits)                                  # ['apple', 'banana', 'cherry']
print(" - ".join(fruits))                      # apple - banana - cherry

# Strings - Checking Content
print("123".isdigit())                         # True
print("abc".isalpha())                         # True
print("abc123".isalnum())                      # True

# Strings - Comparing (case matters)
print("Python" == "python")                    # False
print("Python".lower() == "python".lower())    # True

# Strings - Converting Between Strings and Numbers
print("5" + "5")                               # 55 (joins text)
print(int("5") + int("5"))                     # 10 (adds numbers)
