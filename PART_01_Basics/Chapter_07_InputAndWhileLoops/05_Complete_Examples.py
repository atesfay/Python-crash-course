# Complete examples that combine while loops, input(), lists and dictionaries.
# Examples 1 to 4 run by themselves. Examples 5 to 7 ask you questions,
# so run this file in the terminal.

# Example 1: Saving for a Goal
# Uses: a while loop when you don't know how many rounds you need
print("--- 1. Savings ---")
savings = 0
weeks = 0
while savings < 100:
    savings += 30
    weeks += 1
print(f"It takes {weeks} weeks to save ${savings}.")   # It takes 4 weeks to save $120.

# Example 2: Doubling
# Uses: the same idea with *=
print("\n--- 2. Doubling ---")
grains = 1
days = 0
while grains < 1000:
    grains *= 2
    days += 1
print(f"After {days} days: {grains} grains")           # After 10 days: 1024 grains

# Example 3: Adding the Digits of a Number
# Uses: % and // to take one digit at a time
print("\n--- 3. Digits ---")
number = 472
total = 0
while number > 0:
    total += number % 10              # the last digit: 2, then 7, then 4
    number //= 10                     # remove the last digit
print(f"Sum of the digits: {total}")  # Sum of the digits: 13

# Example 4: Print Queue
# Uses: while with a list, continue
print("\n--- 4. Print Queue ---")
queue = ["report", "", "photo"]
while queue:
    document = queue.pop(0)
    if document == "":
        print("Skipping an empty job.")
        continue
    print(f"Printing {document}.")

# Example 5: Adding Machine
# Uses: break, checking for a number
print("\n--- 5. Adding Machine ---")
total = 0
while True:
    text = input("Enter a whole number, or 'done': ")
    if text == "done":
        break
    if not text.isdigit():
        print("That is not a whole number.")
        continue
    total += int(text)
print(f"Total: {total}")

# Example 6: Three Password Tries
# Uses: a counter, break
# A real program never stores a password in the code. This is only for practice.
print("\n--- 6. Password ---")
password = "python"
tries = 3
while tries > 0:
    guess = input("Password (hint: this language): ")
    if guess == password:
        print("Welcome!")
        break
    tries -= 1
    print(f"Wrong. Tries left: {tries}")
if tries == 0:
    print("You are locked out.")

# Example 7: Menu
# Uses: a loop around if-elif-else, a list
print("\n--- 7. Menu ---")
notes = []
while True:
    choice = input("\n1 = add a note, 2 = show notes, 3 = exit: ")
    if choice == "1":
        notes.append(input("Note: "))
    elif choice == "2":
        if notes:
            for note in notes:
                print(f"- {note}")
        else:
            print("No notes yet.")
    elif choice == "3":
        print("Goodbye!")
        break
    else:
        print("Please choose 1, 2 or 3.")

# Practice: change the code above, then run it again
# 1. Example 1: save $25 a week for $300. How many weeks does it take?
# 2. Example 3: count the digits instead of adding them.
# 3. Example 5: also show how many numbers were entered.
# 4. Example 6: allow five tries.
# 5. Example 7: add an option that deletes the last note.
