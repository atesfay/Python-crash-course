# 6-1. Person
# Store facts about one person in a dictionary, and print each one.

person = {
    "first_name": "sara",
    "last_name": "haddad",
    "age": 30,
    "city": "rome",
}

print(person["first_name"].title())
print(person["last_name"].title())
print(person["age"])  # a number, so title() would not work here
print(person["city"].title())

# OUTPUT
# Sara
# Haddad
# 30
# Rome
