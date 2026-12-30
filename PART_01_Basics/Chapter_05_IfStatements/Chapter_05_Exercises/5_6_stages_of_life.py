# 5-6. Stages of Life
# Use a person's age to decide their stage of life.

# One age for each stage, to check that every block works.
age = 25

if age < 2:
    print("This person is a baby.")
elif age < 4:
    print("This person is a toddler.")
elif age < 13:
    print("This person is a kid.")
elif age < 20:
    print("This person is a teenager.")
elif age < 65:
    print("This person is an adult.")
else:
    print("This person is an elder.")


#list of ages to check that every block works.
print("\nUsing a list of ages:")
for age in [1, 3, 10, 16, 30, 70]:
    if age < 2:
        stage = "a baby"
    elif age < 4:
        stage = "a toddler"
    elif age < 13:
        stage = "a kid"
    elif age < 20:
        stage = "a teenager"
    elif age < 65:
        stage = "an adult"
    else:
        stage = "an elder"
    print(f"Age {age}: this person is {stage}.")

#touple of ages to check that every block works.
print("\nUsing a tuple of ages:")
for age in (1, 3, 10, 16, 30, 70):
    if age < 2:
        stage = "a baby"
    elif age < 4:
        stage = "a toddler"
    elif age < 13:
        stage = "a kid"
    elif age < 20:
        stage = "a teenager"
    elif age < 65:
        stage = "an adult"
    else:
        stage = "an elder"
    print(f"Age {age}: this person is {stage}.")