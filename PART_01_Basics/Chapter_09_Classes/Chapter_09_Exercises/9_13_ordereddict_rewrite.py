# 9-13. OrderedDict Rewrite
# Rewrite the glossary from 6-4 with an OrderedDict.
# Since Python 3.7, normal dictionaries also keep their order, so you will
# rarely need this. You may still see it in older programs.

from collections import OrderedDict

glossary = OrderedDict()  # an object made from the OrderedDict class

glossary["variable"] = "A name that stores a value."
glossary["string"] = "Text inside quotes."
glossary["list"] = "A group of items in order, inside square brackets."
glossary["loop"] = "Code that repeats for each item."
glossary["dictionary"] = "A group of key-value pairs, inside curly braces."

# The words are printed in the order they were added.
for word, meaning in glossary.items():
    print(f"{word.title()}: {meaning}")

# OUTPUT
# Variable: A name that stores a value.
# String: Text inside quotes.
# List: A group of items in order, inside square brackets.
# Loop: Code that repeats for each item.
# Dictionary: A group of key-value pairs, inside curly braces.
