# Avoiding Type Errors with the str() Function

age = 23
#message = "Happy " + age + "rd Birthday!" ==> This will cause a TypeError because you cannot concatenate a string and an integer directly.
message = "Happy " + str(age) + "rd Birthday!"

print(message)

#Integers in Python 2
#Python 2 returns a slightly different result when you divide two integers:

#Python 3
print(3 / 2)
print(3.0 / 2)
print(3 / 2.0)
print(3.0 / 2.0)                    # 1.5 (all four lines print 1.5)

# In Python 2, 3 / 2 gave 1 because the decimal part was dropped.
# In Python 3, use // when you want a whole-number result.
print(3 // 2)                              # 1
print(3.0 // 2)                            # 1.0 (a float in gives a float out)

# Seeing the Type Error Without Stopping the Program
# try/except catches the error (you will learn more about it in a later chapter).
try:
    message = "Happy " + age + "rd Birthday!"
except TypeError as error:
    print(f"TypeError: {error}")           # TypeError: can only concatenate str (not "int") to str

# Three Ways to Fix It
print("Happy " + str(age) + "rd Birthday!")   # 1. convert with str()
print(f"Happy {age}rd Birthday!")             # 2. use an f-string (recommended)
print("Happy", age, "birthday!")              # 3. use commas: print() adds the spaces

# str() Returns a New Value and Does Not Change the Variable
age_text = str(age)
print(type(age))                           # <class 'int'>
print(type(age_text))                      # <class 'str'>

# Numbers and Text Behave Differently
print(age + 1)                             # 24
print(age_text + "1")                      # 231 (joins text)
print(age * 2)                             # 46
print(age_text * 2)                        # 2323 (repeats text)
print(age == age_text)                     # False (23 is not equal to "23")

# Converting Text to a Number with int()
# input() always returns a string, so convert it before doing math:
# age = int(input("How old are you? "))    # uncomment to try it
typed_age = "23"
print(int(typed_age) + 1)                  # 24

# Text That Is Not a Number Causes a ValueError
try:
    int("twenty")
except ValueError as error:
    print(f"ValueError: {error}")          # invalid literal for int() with base 10: 'twenty'

# Example: Birthday Calculations
name = "ada"
birth_year = 2003
current_year = 2026
age = current_year - birth_year            # age after this year's birthday
print(f"{name.title()} turns {age} in {current_year}.")     # Ada turns 23 in 2026.
print(f"Next year {name.title()} will turn {age + 1}.")     # Next year Ada will turn 24.
print(f"{name.title()} turns 100 in {birth_year + 100}.")   # Ada turns 100 in 2103.

# Example: Choosing the Right Ending (st, nd, rd, th)
# "rd" is only right for some ages: 23rd, but 21st, 22nd and 24th.
# This uses if statements and a for loop, which come in later chapters.
for age in [1, 2, 3, 4, 11, 12, 13, 21, 22, 23]:
    if age % 100 in (11, 12, 13):          # 11th, 12th and 13th are special
        ending = "th"
    elif age % 10 == 1:
        ending = "st"
    elif age % 10 == 2:
        ending = "nd"
    elif age % 10 == 3:
        ending = "rd"
    else:
        ending = "th"
    print(f"Happy {age}{ending} Birthday!")
