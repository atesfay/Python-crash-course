# Complete examples that combine if statements, lists and loops.
# Guess what each part prints before you run the file.

# Example 1: Letter Grades
# Uses: if-elif-else inside a loop
print("--- 1. Grades ---")
for score in [95, 82, 71, 40]:
    if score >= 90:
        grade = "A"
    elif score >= 80:
        grade = "B"
    elif score >= 70:
        grade = "C"
    else:
        grade = "F"
    print(f"{score}: {grade}")                # 95: A, 82: B, 71: C, 40: F

# Example 2: Even or Odd
# Uses: %, if-else
print("\n--- 2. Even or Odd ---")
for number in range(1, 5):
    if number % 2 == 0:
        print(f"{number} is even")            # 2 and 4
    else:
        print(f"{number} is odd")             # 1 and 3

# Example 3: What to Wear
# Uses: if-elif-else, then a separate if
print("\n--- 3. Weather ---")
temperature = 8
is_raining = True
if temperature < 10:
    print("Wear a coat.")                     # printed
elif temperature < 20:
    print("Wear a sweater.")
else:
    print("Wear a T-shirt.")
if is_raining:
    print("Take an umbrella.")                # printed

# Example 4: Store Discount
# Uses: and, or
print("\n--- 4. Discount ---")
total = 80
is_member = True
if is_member and total >= 100:
    discount = 20
elif is_member or total >= 100:
    discount = 10                             # member, but under $100
else:
    discount = 0
final_price = total - total * discount / 100
print(f"{discount}% off: ${final_price:.2f}") # 10% off: $72.00

# Example 5: Bank Withdrawals
# Uses: if-elif-else, updating a variable
print("\n--- 5. Bank ---")
balance = 100
for amount in [30, 90, -5]:
    if amount <= 0:
        print(f"{amount}: not a valid amount")
    elif amount > balance:
        print(f"{amount}: not enough money")
    else:
        balance -= amount
        print(f"{amount}: ok, {balance} left")
# 30: ok, 70 left
# 90: not enough money
# -5: not a valid amount

# Example 6: Password Check
# Uses: separate ifs, a list of problems, an empty-list test
print("\n--- 6. Password ---")
password = "python"
problems = []
if len(password) < 8:
    problems.append("use at least 8 characters")
if password.lower() == password:
    problems.append("add a capital letter")
if password.isalpha():
    problems.append("add a number")
if problems:
    for problem in problems:
        print(f"Please {problem}.")           # all three problems
else:
    print("Good password!")

# Example 7: Finding the Largest Number Without max()
# Uses: if inside a loop
print("\n--- 7. Largest ---")
numbers = [12, 45, 7, 31]
largest = numbers[0]                          # start with the first item
for number in numbers:
    if number > largest:
        largest = number
print(f"Largest: {largest}")                  # Largest: 45

# Example 8: Leap Years
# Uses: and, or, brackets
# A leap year divides by 4, but not by 100, unless it also divides by 400.
print("\n--- 8. Leap Years ---")
for year in [1900, 2000, 2024, 2026]:
    if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
        print(f"{year} is a leap year")       # 2000 and 2024
    else:
        print(f"{year} is not a leap year")   # 1900 and 2026

# Example 9: FizzBuzz (a famous interview question)
# Divides by 3: Fizz. Divides by 5: Buzz. Divides by both: FizzBuzz.
# Test "both" first, because the order matters.
print("\n--- 9. FizzBuzz ---")
for number in range(1, 16):
    if number % 3 == 0 and number % 5 == 0:
        print("FizzBuzz")                     # 15
    elif number % 3 == 0:
        print("Fizz")                         # 3, 6, 9, 12
    elif number % 5 == 0:
        print("Buzz")                         # 5, 10
    else:
        print(number)

# Practice: change the code above, then run it again
# 1. Example 1: add a "D" grade for scores from 60 to 69.
# 2. Example 3: which temperature prints "Wear a sweater."? Try 10 and 20.
# 3. Example 6: find a password that prints "Good password!".
# 4. Example 7: find the smallest number instead.
# 5. Example 9: move the "both" test to the end. What happens to 15, and why?
