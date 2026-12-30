# 5-1. Conditional Tests
# Write 10 tests and predict each result: 5 are True and 5 are False.

car = "subaru"
print("Is car == 'subaru'? I predict True.")
print(car == "subaru")

print("\nIs car == 'audi'? I predict False.")
print(car == "audi")

print("\nIs car != 'audi'? I predict True.")
print(car != "audi")

print("\nIs car == 'Subaru'? I predict False.")
print(car == "Subaru")  # capital letters matter

age = 20
print("\nIs age == 20? I predict True.")
print(age == 20)

print("\nIs age > 30? I predict False.")
print(age > 30)

print("\nIs age >= 18? I predict True.")
print(age >= 18)

print("\nIs age < 20? I predict False.")
print(age < 20)  # 20 is not less than 20

colors = ["red", "green", "blue"]
print("\nIs 'red' in colors? I predict True.")
print("red" in colors)

print("\nIs 'pink' in colors? I predict False.")
print("pink" in colors)

# OUTPUT
# Is car == 'subaru'? I predict True.
# True
#
# Is car == 'audi'? I predict False.
# False
#
# Is car != 'audi'? I predict True.
# True
#
# Is car == 'Subaru'? I predict False.
# False
#
# Is age == 20? I predict True.
# True
#
# Is age > 30? I predict False.
# False
#
# Is age >= 18? I predict True.
# True
#
# Is age < 20? I predict False.
# False
#
# Is 'red' in colors? I predict True.
# True
#
# Is 'pink' in colors? I predict False.
# False
