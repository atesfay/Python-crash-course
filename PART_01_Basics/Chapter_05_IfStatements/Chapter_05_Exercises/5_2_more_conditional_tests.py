# 5-2. More Conditional Tests
# Write at least one True and one False test for each kind of comparison.

print("--- Strings: equal and not equal ---")
city = "paris"
print("Is city == 'paris'? I predict True.")
print(city == "paris")
print("Is city == 'rome'? I predict False.")
print(city == "rome")
print("Is city != 'rome'? I predict True.")
print(city != "rome")
print("Is city != 'paris'? I predict False.")
print(city != "paris")

print("\n--- The lower() method ---")
name = "Sara"
print("Is name.lower() == 'sara'? I predict True.")
print(name.lower() == "sara")
print("Is name.lower() == 'Sara'? I predict False.")
print(name.lower() == "Sara")  # lower() gives 'sara', with a small s

print("\n--- Numbers ---")
score = 75
print("Is score == 75? I predict True.")
print(score == 75)
print("Is score == 80? I predict False.")
print(score == 80)
print("Is score != 80? I predict True.")
print(score != 80)
print("Is score != 75? I predict False.")
print(score != 75)
print("Is score > 70? I predict True.")
print(score > 70)
print("Is score > 75? I predict False.")
print(score > 75)
print("Is score < 80? I predict True.")
print(score < 80)
print("Is score < 50? I predict False.")
print(score < 50)
print("Is score >= 75? I predict True.")
print(score >= 75)
print("Is score >= 90? I predict False.")
print(score >= 90)
print("Is score <= 75? I predict True.")
print(score <= 75)
print("Is score <= 60? I predict False.")
print(score <= 60)

print("\n--- and: both sides must be True ---")
age = 25
has_ticket = False
print("Is age >= 18 and age < 65? I predict True.")
print(age >= 18 and age < 65)
print("Is age >= 18 and has_ticket? I predict False.")
print(age >= 18 and has_ticket)

print("\n--- or: one True side is enough ---")
print("Is age >= 18 or has_ticket? I predict True.")
print(age >= 18 or has_ticket)
print("Is age < 18 or has_ticket? I predict False.")
print(age < 18 or has_ticket)

print("\n--- in and not in ---")
pets = ["dog", "cat", "fish"]
print("Is 'cat' in pets? I predict True.")
print("cat" in pets)
print("Is 'bird' in pets? I predict False.")
print("bird" in pets)
print("Is 'bird' not in pets? I predict True.")
print("bird" not in pets)
print("Is 'dog' not in pets? I predict False.")
print("dog" not in pets)

# OUTPUT
# --- Strings: equal and not equal ---
# Is city == 'paris'? I predict True.
# True
# Is city == 'rome'? I predict False.
# False
# Is city != 'rome'? I predict True.
# True
# Is city != 'paris'? I predict False.
# False
#
# --- The lower() method ---
# Is name.lower() == 'sara'? I predict True.
# True
# Is name.lower() == 'Sara'? I predict False.
# False
#
# --- Numbers ---
# Is score == 75? I predict True.
# True
# Is score == 80? I predict False.
# False
# Is score != 80? I predict True.
# True
# Is score != 75? I predict False.
# False
# Is score > 70? I predict True.
# True
# Is score > 75? I predict False.
# False
# Is score < 80? I predict True.
# True
# Is score < 50? I predict False.
# False
# Is score >= 75? I predict True.
# True
# Is score >= 90? I predict False.
# False
# Is score <= 75? I predict True.
# True
# Is score <= 60? I predict False.
# False
#
# --- and: both sides must be True ---
# Is age >= 18 and age < 65? I predict True.
# True
# Is age >= 18 and has_ticket? I predict False.
# False
#
# --- or: one True side is enough ---
# Is age >= 18 or has_ticket? I predict True.
# True
# Is age < 18 or has_ticket? I predict False.
# False
#
# --- in and not in ---
# Is 'cat' in pets? I predict True.
# True
# Is 'bird' in pets? I predict False.
# False
# Is 'bird' not in pets? I predict True.
# True
# Is 'dog' not in pets? I predict False.
# False
