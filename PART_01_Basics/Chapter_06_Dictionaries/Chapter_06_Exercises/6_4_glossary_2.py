# 6-4. Glossary 2
# Print the glossary from 6-3 with a loop, then add five more words.

glossary = {
    "variable": "A name that stores a value.",
    "string": "Text inside quotes.",
    "list": "A group of items in order, inside square brackets.",
    "loop": "Code that repeats for each item.",
    "dictionary": "A group of key-value pairs, inside curly braces.",
}

# \n starts a new line, and \t indents the meaning.
print("orginal glossary:")
for word, meaning in glossary.items():
    print(f"{word.title()}: {meaning}")

# OUTPUT
# Variable: A name that stores a value.
# String: Text inside quotes.
# List: A group of items in order, inside square brackets.
# Loop: Code that repeats for each item.
# Dictionary: A group of key-value pairs, inside curly braces.

# Five new words. The loop below does not need to change.
glossary["tuple"] = "A group of items that can't be changed."
glossary["boolean"] = "A value that is either True or False."
glossary["comment"] = "A note in the code that Python ignores."
glossary["key"] = "The name used to look up a value in a dictionary."
glossary["index"] = "The position of an item in a list, starting at 0."

print("\nupdated glossary:")
for word, meaning in glossary.items():
    print(f"{word.title()}: {meaning}")

# OUTPUT
# Variable: A name that stores a value.
# String: Text inside quotes.
# List: A group of items in order, inside square brackets.
# Loop: Code that repeats for each item.
# Dictionary: A group of key-value pairs, inside curly braces.
# Tuple: A group of items that can't be changed.
# Boolean: A value that is either True or False.
# Comment: A note in the code that Python ignores.
# Key: The name used to look up a value in a dictionary.
# Index: The position of an item in a list, starting at 0.

# .update() method can also be used to add new key-value pairs to a dictionary. For example:
glossary.update({"function": "A block of code that performs a specific task."})

print("\nupdated glossary with .update() method:")
for word, meaning in glossary.items():
    print(f"{word.title()}: {meaning}")

# OUTPUT
# Variable: A name that stores a value.
# String: Text inside quotes.
# List: A group of items in order, inside square brackets.  
# Loop: Code that repeats for each item.
# Dictionary: A group of key-value pairs, inside curly braces.
# Tuple: A group of items that can't be changed.
# Boolean: A value that is either True or False.
# Comment: A note in the code that Python ignores.
# Key: The name used to look up a value in a dictionary.
# Index: The position of an item in a list, starting at 0.
# Function: A block of code that performs a specific task.

