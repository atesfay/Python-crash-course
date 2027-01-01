# While with Lists - Moving Items from One List to Another
# Do not change a list while a for loop is going through it. Use while instead.
unconfirmed = ["alice", "brian", "candace"]
confirmed = []

while unconfirmed:                    # True until the list is empty
    user = unconfirmed.pop()
    print(f"Checking {user.title()}")
    confirmed.append(user)

print(confirmed)                      # ['candace', 'brian', 'alice'] (pop takes from the end)
print(unconfirmed)                    # []

# While with Lists - Keeping the Original Order
# pop(0) takes from the front.
waiting = ["alice", "brian", "candace"]
served = []
while waiting:
    served.append(waiting.pop(0))
print(served)                         # ['alice', 'brian', 'candace']

# While with Lists - Removing Every Copy of a Value
# remove() deletes only the first match, so repeat it.
pets = ["dog", "cat", "fish", "cat", "rabbit", "cat"]
while "cat" in pets:
    pets.remove("cat")
print(pets)                           # ['dog', 'fish', 'rabbit']

# While with Lists - Why Not a for Loop?
# Removing items during a for loop makes Python skip some of them.
numbers = [2, 4, 6, 7]
for number in numbers:
    if number % 2 == 0:
        numbers.remove(number)
print(numbers)                        # [4, 7] (wrong: 4 was skipped)

# While with Dictionaries - Filling a Dictionary from a List
# In a real program, the answers would come from input().
answers = [("eric", "denali"), ("lynn", "devil's thumb")]
responses = {}
while answers:
    name, mountain = answers.pop(0)
    responses[name] = mountain
print(responses)                      # {'eric': 'denali', 'lynn': "devil's thumb"}
