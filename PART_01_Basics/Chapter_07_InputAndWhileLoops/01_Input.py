# This program asks you questions. Run it in the terminal and type your answers.

# Input - Asking the User a Question
# input() shows the text, waits for the user, and gives back what they typed.
name = input("What is your name? ")
print(f"Hello, {name.title()}!")

# Input - A Longer Question
# Build the text first, then pass it to input().
prompt = "\nI can personalize the messages you see."
prompt += "\nWhat is your favorite color? "
color = input(prompt)
print(f"{color.title()} is a great color!")

# Input - The Answer Is Always a String
age = input("\nHow old are you? ")
print(type(age))                      # <class 'str'>, even if you typed a number

# Input - Turning the Answer into a Number with int()
# Without int(), age >= 18 causes a TypeError.
age = int(age)
print(f"Next year you will be {age + 1}.")
if age >= 18:
    print("You are old enough to vote.")
else:
    print(f"You can vote in {18 - age} years.")

# Input - Asking for a Number in One Line
number = int(input("\nEnter a whole number, and I'll say if it's even or odd: "))
if number % 2 == 0:
    print(f"{number} is even.")
else:
    print(f"{number} is odd.")

# Input - Decimal Numbers Need float()
price = float(input("\nEnter a price, such as 4.50: "))
print(f"Two of them cost ${price * 2:.2f}.")

# Common mistake: typing letters when int() expects a number.
# int("ten") causes a ValueError. You will learn to handle this in Chapter 10.
