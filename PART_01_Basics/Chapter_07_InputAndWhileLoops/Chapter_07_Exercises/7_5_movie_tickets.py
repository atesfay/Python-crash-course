# 7-5. Movie Tickets
# Under 3 is free, ages 3 to 12 pay $10, and everyone over 12 pays $15.

prompt = "How old are you? Enter 'quit' to finish: "

while True:
    answer = input(prompt)
    if answer == "quit":
        break

    # Convert to a number only after checking for 'quit'.
    age = int(answer)
    if age < 3:
        print("Your ticket is free!")
    elif age <= 12:
        print("Your ticket is $10.")
    else:
        print("Your ticket is $15.")

# OUTPUT (example)
# How old are you? Enter 'quit' to finish: 2
# Your ticket is free!
# How old are you? Enter 'quit' to finish: 12
# Your ticket is $10.
# How old are you? Enter 'quit' to finish: 30
# Your ticket is $15.
# How old are you? Enter 'quit' to finish: quit
