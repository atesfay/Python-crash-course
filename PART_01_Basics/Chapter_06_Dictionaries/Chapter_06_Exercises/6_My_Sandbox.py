# 6-3. Glossary
# Store five programming words and their meanings, and print them neatly.

glossary = {
    "variable": "A name that stores a value.",
    "string": "Text inside quotes.",
    "list": "A group of items in order, inside square brackets.",
    "loop": "Code that repeats for each item.",
    "dictionary": "A group of key-value pairs, inside curly braces.",
}

# \n starts a new line, and \t indents the meaning.
print(f"Variable:\n\t{glossary['variable']}")
print(f"\nString:\n\t{glossary['string']}")
print(f"\nList:\n\t{glossary['list']}")
print(f"\nLoop:\n\t{glossary['loop']}")
print(f"\nDictionary:\n\t{glossary['dictionary']}")

# OUTPUT
# Variable:
# 	A name that stores a value.
#
# String:
# 	Text inside quotes.
#
# List:
# 	A group of items in order, inside square brackets.
#
# Loop:
# 	Code that repeats for each item.
#
# Dictionary:
# 	A group of key-value pairs, inside curly braces.

# For loop version
print("\nUsing a for loop to print glossary terms:")
for term, meaning in glossary.items():
    print(f"{term.title()}:\n\t{meaning}")  

# OUTPUT
# Using a for loop to print glossary terms:
# Variable: 
# 	A name that stores a value.
# String:
# 	Text inside quotes.
# List:
# 	A group of items in order, inside square brackets.
# Loop:
# 	Code that repeats for each item.
# Dictionary:
# 	A group of key-value pairs, inside curly braces.    
