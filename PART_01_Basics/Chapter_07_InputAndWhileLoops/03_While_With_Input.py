# This program asks you questions. Run it in the terminal and type your answers.

# While with Input - Letting the User Choose When to Quit
# message starts empty, so there is something to compare the first time.
prompt = "Type something, and I will repeat it."
prompt += "\nEnter 'quit' to go on: "
message = ""
while message != "quit":
    message = input(prompt)
    if message != "quit":
        print(message)

# While with Input - The Same Idea with a Flag
# A flag helps when several different things could stop the program.
print("\n--- With a flag ---")
active = True
while active:
    message = input("Say something, or 'quit': ")
    if message == "quit":
        active = False
    else:
        print(message.upper())

# While with Input - The Same Idea with break
print("\n--- With break ---")
while True:
    city = input("Name a city you have visited, or 'quit': ")
    if city == "quit":
        break
    print(f"I'd love to go to {city.title()}!")

# While with Input - Accepting Quit, QUIT and " quit "
print("\n--- Any kind of quit ---")
while True:
    word = input("Enter a word, or 'quit': ").strip().lower()
    if word == "quit":
        break
    print(f"{word} has {len(word)} letters.")

# While with Input - Asking Again Until the Answer Is Valid
print("\n--- Asking again ---")
answer = ""
while answer not in ["yes", "no"]:
    answer = input("Do you like Python? (yes/no) ").strip().lower()
print(f"You said {answer}.")

# While with Input - Asking Again Until It Is a Number
# isdigit() is True when the text has only digits, so int() is safe.
text = input("\nHow many books do you own? ")
while not text.isdigit():
    text = input("Please enter a whole number: ")
print(f"With one more, you will have {int(text) + 1}.")
