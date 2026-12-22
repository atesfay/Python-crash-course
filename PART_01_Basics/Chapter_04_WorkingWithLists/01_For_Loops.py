# For Loops - Doing Something with Every Item
# Read it as: "for each magician in the list of magicians, print the magician"
magicians = ["alice", "david", "carolina"]
for magician in magicians:
    print(magician)                   # alice, david, carolina (one per line)

# For Loops - Doing More Work Inside the Loop
# Every indented line runs once for each item.
for magician in magicians:
    print(f"{magician.title()}, that was a great trick!")
    print(f"I can't wait to see your next trick, {magician.title()}.\n")

# For Loops - Doing Something After the Loop
# This line is not indented, so it runs only once, at the end.
print("Thank you, everyone!")

# For Loops - Common Indentation Mistakes
# 1. Forgetting to indent: IndentationError, and the program does not run.
#        for magician in magicians:
#        print(magician)
#
# 2. Forgetting the colon: SyntaxError.
#        for magician in magicians
#            print(magician)
#
# 3. Forgetting to indent the second line: no error, but the wrong result.
for magician in magicians:
    print(f"Hello, {magician.title()}!")
print(f"Goodbye, {magician.title()}!")   # only Carolina: the variable keeps the last item

# For Loops - Building a New List
names = ["ada", "grace", "alan"]
capital_names = []                    # start empty, before the loop
for name in names:
    capital_names.append(name.title())
print(capital_names)                  # ['Ada', 'Grace', 'Alan']

# For Loops - Adding Up a Total
prices = [5, 10, 20]
total = 0                             # start at 0, before the loop
for price in prices:
    total += price
    print(f"Added {price}, total is now {total}")   # totals: 5, 15, 35
print(f"Final total: {total}")        # Final total: 35

# For Loops - Counting Items with enumerate()
# enumerate() gives a number and an item each time.
for number, name in enumerate(names, start=1):
    print(f"{number}. {name.title()}")              # 1. Ada, 2. Grace, 3. Alan

# For Loops - Looping Over Two Lists with zip()
languages = ["python", "cobol", "assembly"]
for name, language in zip(names, languages):
    print(f"{name.title()} likes {language.title()}.")

# For Loops - Looping Over a String
for letter in "abc":
    print(letter)                     # a, b, c (one per line)
