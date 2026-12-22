# Complete examples that combine loops, range(), slices and tuples.
# Guess what each part prints before you run the file.

# Example 1: Shopping Receipt
# Uses: zip, a running total, formatting
print("--- 1. Receipt ---")
items = ["bread", "milk", "cheese"]
prices = [2.50, 1.20, 4.75]
total = 0
for item, price in zip(items, prices):
    print(f"{item.title()}: ${price:.2f}")
    total += price
print(f"Total: ${total:.2f}")                 # Total: $8.45

# Example 2: Multiplication Table
# Uses: range
print("\n--- 2. Table of 7 ---")
for number in range(1, 6):
    print(f"7 x {number} = {7 * number}")     # last line: 7 x 5 = 35

# Example 3: Countdown
# Uses: range with a negative step
print("\n--- 3. Countdown ---")
for number in range(3, 0, -1):
    print(number)                             # 3, 2, 1
print("Go!")

# Example 4: Top Three Scores
# Uses: sorted, a slice, enumerate
print("\n--- 4. Top Three ---")
scores = [72, 95, 88, 60, 91]
top_three = sorted(scores, reverse=True)[:3]
for place, score in enumerate(top_three, start=1):
    print(f"{place}. {score}")                # 1. 95, 2. 91, 3. 88

# Example 5: Celsius to Fahrenheit
# Uses: a list comprehension
print("\n--- 5. Temperatures ---")
celsius = [0, 10, 25, 100]
fahrenheit = [temp * 9 / 5 + 32 for temp in celsius]
print(fahrenheit)                             # [32.0, 50.0, 77.0, 212.0]

# Example 6: Savings Plan
# Uses: range, a running total
print("\n--- 6. Savings ---")
savings = 100
for month in range(1, 5):
    savings += 50
    print(f"Month {month}: ${savings}")       # last line: Month 4: $300

# Example 7: Star Triangle
# Uses: range, repeating a string
print("\n--- 7. Triangle ---")
for size in range(1, 5):
    print("*" * size)                         # 1 star, then 2, 3 and 4

# Example 8: Days of the Week
# Uses: a tuple, slices, a loop
print("\n--- 8. Days ---")
days = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")
print(f"Work days: {days[:5]}")               # Work days: ('Mon', 'Tue', 'Wed', 'Thu', 'Fri')
for day in days[5:]:
    print(f"Rest on {day}")                   # Rest on Sat, Rest on Sun

# Example 9: A Loop Inside a Loop
# For each row, the inner loop goes through every seat.
print("\n--- 9. Seats ---")
for row in ["A", "B"]:
    for seat in range(1, 4):
        print(f"{row}{seat}")                 # A1, A2, A3, B1, B2, B3

# Practice: change the code above, then run it again
# 1. Example 1: add a fourth item with a price. Do you need to change the loop?
# 2. Example 2: show the table of 9, all the way to 9 x 10.
# 3. Example 4: show the three LOWEST scores instead.
# 4. Example 6: indent the print line less, so it is outside the loop. What changes?
# 5. Example 7: make the triangle upside down.
