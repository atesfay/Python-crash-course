# 5-11. Ordinal Numbers
# Print the numbers 1 to 9 with the right ending: 1st, 2nd, 3rd, 4th...

numbers = list(range(1, 10))
for number in numbers:
    if number == 1:
        print("1st")
    elif number == 2:
        print("2nd")
    elif number == 3:
        print("3rd")
    else:
        print(f"{number}th")

# OUTPUT
# 1st
# 2nd
# 3rd
# 4th
# 5th
# 6th
# 7th
# 8th
# 9th
