# 6-12. Extensions
# Extend the favorite languages example from the chapter:
# 1. Each person can choose several languages.
# 2. The sentence changes when a person chose only one.
# 3. The program counts the votes for each language.

favorite_languages = {
    "jen": ["python", "ruby"],
    "sarah": ["c"],
    "edward": ["ruby", "go"],
    "phil": ["python", "haskell"],
}

for name, languages in favorite_languages.items():
    if len(languages) == 1:
        print(f"{name.title()}'s favorite language is {languages[0].title()}.")
    else:
        print(f"{name.title()}'s favorite languages are:")
        for language in languages:
            print(f"- {language.title()}")

# Start with no votes, and add 1 each time a language appears.
votes = {}
for languages in favorite_languages.values():
    for language in languages:
        if language in votes:
            votes[language] += 1
        else:
            votes[language] = 1

print("\nVotes:")
for language in sorted(votes):
    print(f"{language.title()}: {votes[language]}")

# OUTPUT
# Jen's favorite languages are:
# - Python
# - Ruby
# Sarah's favorite language is C.
# Edward's favorite languages are:
# - Ruby
# - Go
# Phil's favorite languages are:
# - Python
# - Haskell
#
# Votes:
# C: 1
# Go: 1
# Haskell: 1
# Python: 2
# Ruby: 2
