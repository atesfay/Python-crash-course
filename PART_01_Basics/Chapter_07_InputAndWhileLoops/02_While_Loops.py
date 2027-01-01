# While Loops - Repeating While a Test Is True
# A for loop runs once per item. A while loop runs until its test is False.
number = 1
while number <= 5:
    print(number)                     # 1, 2, 3, 4, 5
    number += 1                       # without this line, the loop never ends

# While Loops - What Is the Value After the Loop?
print(f"After the loop: {number}")    # After the loop: 6 (6 <= 5 is False, so it stopped)

# While Loops - Counting Down
count = 3
while count > 0:
    print(count)                      # 3, 2, 1
    count -= 1
print("Go!")

# While Loops - The Test Can Be False from the Start
number = 10
while number < 5:
    print("This never prints.")

# While Loops - Using a Flag
# A flag is a True/False variable that keeps the loop running.
active = True
total = 0
while active:
    total += 10
    print(f"Total: {total}")          # 10, 20, 30
    if total >= 30:
        active = False

# While Loops - Stopping at Once with break
number = 1
while True:                           # always True, so only break can stop it
    if number == 4:
        break
    print(number)                     # 1, 2, 3
    number += 1

# While Loops - Skipping One Round with continue
# continue goes straight back to the test at the top.
number = 0
while number < 10:
    number += 1
    if number % 2 == 0:
        continue                      # skip even numbers
    print(number)                     # 1, 3, 5, 7, 9

# break and continue also work in for loops
for letter in "python":
    if letter == "h":
        break
    print(letter)                     # p, y, t

# While Loops - Infinite Loops
# This loop never ends, because x never changes. Press Ctrl + C to stop one.
#     x = 1
#     while x <= 5:
#         print(x)

# for or while?
#   You have a list, or know how many times  -> for
#   You are waiting for something to happen  -> while
