# Conditional Tests - Every Test Is True or False
# = stores a value. == asks a question: "are these equal?"
car = "bmw"
print(car == "bmw")                   # True
print(car == "audi")                  # False
print(car != "audi")                  # True (!= means "not equal")

# Conditional Tests - Capital Letters Matter
car = "Audi"
print(car == "audi")                  # False
print(car.lower() == "audi")          # True
print(car)                            # Audi (lower() did not change the variable)

# Conditional Tests - Comparing Numbers
age = 18
print(age == 18)                      # True
print(age < 21)                       # True
print(age <= 18)                      # True (less than or equal)
print(age > 18)                       # False
print(age >= 18)                      # True (greater than or equal)

# Conditional Tests - and, or, not
age_0 = 22
age_1 = 18
print(age_0 >= 21 and age_1 >= 21)    # False (and: both must be True)
print(age_0 >= 21 or age_1 >= 21)     # True (or: one is enough)
print(not age_0 >= 21)                # False (not: flips the answer)

# Conditional Tests - Between Two Numbers
temperature = 22
print(temperature >= 18 and temperature <= 25)   # True
print(18 <= temperature <= 25)                   # True (shorter, same meaning)

# Conditional Tests - Is It in the List?
toppings = ["mushrooms", "onions", "pineapple"]
print("mushrooms" in toppings)        # True
print("pepperoni" in toppings)        # False
print("pepperoni" not in toppings)    # True

# Conditional Tests - Boolean Variables
# A boolean stores True or False. Note the capital T and F, and no quotes.
game_active = True
can_edit = False
print(game_active)                    # True
print(not can_edit)                   # True
print(type(game_active))              # <class 'bool'>

# Conditional Tests - A Common Mistake with or
# Wrong: this asks 'is color "red"?' or 'is "blue" a non-empty string?' (always yes)
color = "green"
print(bool(color == "red" or "blue"))         # True (wrong answer!)
print(color == "red" or color == "blue")      # False (correct)
print(color in ["red", "blue"])               # False (correct and shorter)
