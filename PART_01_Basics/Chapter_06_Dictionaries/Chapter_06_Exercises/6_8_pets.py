# 6-8. Pets
# Make a dictionary for each pet, store them in a list, and print everything.

# Each dictionary is named after the pet.
milo = {"kind": "dog", "owner": "sara"}
luna = {"kind": "cat", "owner": "omar"}
kiwi = {"kind": "parrot", "owner": "lina"}

# A variable's name is not part of its data, so store each pet's name too.
milo["name"] = "milo"
luna["name"] = "luna"
kiwi["name"] = "kiwi"

pets = [milo, luna, kiwi]

for pet in pets:
    print(f"\n{pet['name'].title()}")
    print(f"\tKind: {pet['kind']}")
    print(f"\tOwner: {pet['owner'].title()}")

# OUTPUT
#
# Milo
# 	Kind: dog
# 	Owner: Sara
#
# Luna
# 	Kind: cat
# 	Owner: Omar
#
# Kiwi
# 	Kind: parrot
# 	Owner: Lina
