# if - Run Code Only When a Test Is True
age = 19
if age >= 18:
    print("You are old enough to vote!")      # printed
    print("Have you registered yet?")         # printed (same indentation)
print("This line always runs.")               # printed (not indented)

# if-else - Choose Between Two Actions
age = 17
if age >= 18:
    print("You can vote.")
else:
    print("You are too young to vote.")       # printed

# if-elif-else - Choose One of Several Actions
# Python stops at the first test that is True and skips the rest.
age = 12
if age < 4:
    price = 0
elif age < 18:
    price = 25                                # this one runs
else:
    price = 40
print(f"Your admission cost is ${price}.")    # Your admission cost is $25.

# if-elif-else - Several elif Blocks
age = 70
if age < 4:
    price = 0
elif age < 18:
    price = 25
elif age < 65:
    price = 40
else:
    price = 20                                # this one runs
print(f"Your admission cost is ${price}.")    # Your admission cost is $20.

# if-elif-else - The Order Matters
# 95 is also >= 60, so testing 60 first gives the wrong answer.
score = 95
if score >= 60:
    print("Wrong order: D")                   # printed, but 95 should be an A
elif score >= 90:
    print("Wrong order: A")

if score >= 90:
    print("Right order: A")                   # printed
elif score >= 60:
    print("Right order: D")

# Separate ifs - Checking Every Condition
# Use separate if statements when more than one can be True.
toppings = ["mushrooms", "extra cheese"]
if "mushrooms" in toppings:
    print("Adding mushrooms.")                # printed
if "pepperoni" in toppings:
    print("Adding pepperoni.")
if "extra cheese" in toppings:
    print("Adding extra cheese.")             # printed

# With elif, Python would stop after the first match
if "mushrooms" in toppings:
    print("Only mushrooms get added.")        # printed
elif "extra cheese" in toppings:
    print("The cheese is forgotten.")

# if Inside if (Nested)
has_ticket = True
age = 15
if has_ticket:
    if age >= 18:
        print("Welcome in.")
    else:
        print("Please come with an adult.")   # printed
else:
    print("Please buy a ticket.")

# One-Line if-else
# Pattern: value_if_true if test else value_if_false
age = 20
status = "adult" if age >= 18 else "minor"
print(status)                                 # adult

# Which one should I use?
#   One action, or nothing         -> if
#   Exactly one of two actions     -> if-else
#   Exactly one of many actions    -> if-elif-else
#   Several actions could happen   -> separate if statements
