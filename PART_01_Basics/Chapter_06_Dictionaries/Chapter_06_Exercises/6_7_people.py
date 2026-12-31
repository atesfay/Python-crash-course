# 6-7. People
# Start with the person from 6-1, add two more, and store all three in a list.

person_1 = {
    "first_name": "sara",
    "last_name": "haddad",
    "age": 30,
    "city": "rome",
}
person_2 = {
    "first_name": "omar",
    "last_name": "khalil",
    "age": 25,
    "city": "cairo",
}
person_3 = {
    "first_name": "lina",
    "last_name": "berg",
    "age": 41,
    "city": "oslo",
}

people = [person_1, person_2, person_3]

# Each time through the loop, person is one whole dictionary.
for person in people:
    full_name = f"{person['first_name']} {person['last_name']}"
    print(f"{full_name.title()}, {person['age']}, lives in {person['city'].title()}.")

# OUTPUT
# Sara Haddad, 30, lives in Rome.
# Omar Khalil, 25, lives in Cairo.
# Lina Berg, 41, lives in Oslo.
