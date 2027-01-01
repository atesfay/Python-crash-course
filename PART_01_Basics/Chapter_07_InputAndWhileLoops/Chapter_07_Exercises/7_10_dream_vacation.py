# 7-10. Dream Vacation
# Ask several people about their dream vacation, then print the results.

responses = {}

while True:
    name = input("\nWhat is your name? ")
    place = input("If you could visit one place in the world, where would you go? ")
    responses[name] = place  # the name is the key, and the place is the value

    repeat = input("Would another person like to answer? (yes/no) ")
    if repeat.lower() == "no":
        break

print("\n--- Poll Results ---")
for name, place in responses.items():
    print(f"{name.title()} would like to visit {place.title()}.")

# OUTPUT (example)
#
# What is your name? sara
# If you could visit one place in the world, where would you go? japan
# Would another person like to answer? (yes/no) yes
#
# What is your name? omar
# If you could visit one place in the world, where would you go? peru
# Would another person like to answer? (yes/no) no
#
# --- Poll Results ---
# Sara would like to visit Japan.
# Omar would like to visit Peru.
