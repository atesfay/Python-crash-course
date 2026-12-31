# 6-6. Polling
# Thank the people who took the poll, and invite the ones who did not.

favorite_languages = {
    "jen": "python",
    "sarah": "c",
    "edward": "ruby",
    "phil": "python",
}

# Some of these people are in the dictionary, and some are not.
people = ["jen", "maria", "phil", "david"]

for person in people:
    if person in favorite_languages:
        print(f"Thank you for taking the poll, {person.title()}!")
    else:
        print(f"{person.title()}, please take our poll!")

# OUTPUT
# Thank you for taking the poll, Jen!
# Maria, please take our poll!
# Thank you for taking the poll, Phil!
# David, please take our poll!
