# Numbers - Integers

print(2 + 5)
print(3 - 2)
print(2 * 3)
print(3 / 2)

print(3 ** 2)
print(3 ** 3)
print(10 ** 6)


# Numbers - Order of Operations
print(2 + 3 * 4)
print((2 + 3) * 4)

# Numbers - Floats
print(0.1 + 0.1)
print(0.2 + 0.2)
print(2 * 0.1)
print(2 * 0.2) 

# Numbers - Floats Are Not Always Exact
print(0.1 + 0.2)                      # 0.30000000000000004
print(3 * 0.1)                        # 0.30000000000000004
print(0.1 + 0.2 == 0.3)               # False
print(round(0.1 + 0.2, 2) == 0.3)     # True (round before comparing)

# Numbers - Integers and Floats Together
print(4 / 2)                          # 2.0 (/ always gives a float)
print(1 + 2.0)                        # 3.0 (int with float gives a float)

# Numbers - Floor Division and Remainder (Modulo)
print(7 // 2)                         # 3 (rounds down to a whole number)
print(-7 // 2)                        # -4 (down means toward the smaller number)
print(7 % 2)                          # 1 (what is left over)
print(divmod(7, 2))                   # (3, 1) (both results at once)

# A remainder of 0 when dividing by 2 means the number is even
print(10 % 2 == 0)                    # True
print(7 % 2 == 0)                     # False

# Example: convert minutes to hours and minutes
total_minutes = 135
hours = total_minutes // 60
minutes = total_minutes % 60
print(f"{total_minutes} minutes is {hours}h {minutes}m")  # 135 minutes is 2h 15m

# Numbers - More Order of Operations
print(2 * 3 ** 2)                     # 18 (** happens before *)
print(-3 ** 2)                        # -9 (same as -(3 ** 2))
print((-3) ** 2)                      # 9
print(10 - 4 - 3)                     # 3 (left to right)

# Numbers - Underscores in Large Numbers
universe_age = 14_000_000_000
print(universe_age)                   # 14000000000 (underscores are not printed)
print(f"{universe_age:,}")            # 14,000,000,000

# Numbers - Assigning Several Variables at Once
x, y, z = 1, 2, 3
print(x, y, z)                        # 1 2 3

# Numbers - Updating a Variable
score = 10
score += 5                            # same as score = score + 5
print(score)                          # 15
score -= 3
print(score)                          # 12
score *= 2
print(score)                          # 24
score /= 4
print(score)                          # 6.0 (division gives a float)

# Numbers - Constants
# Capital letters tell other programmers not to change the value.
# This is only a convention: Python does not enforce it.
MAX_CONNECTIONS = 5000
print(MAX_CONNECTIONS)                # 5000

# Numbers - Checking the Type
print(type(5))                        # <class 'int'>
print(type(5.0))                      # <class 'float'>

# Numbers - Converting
print(int(3.9))                       # 3 (cuts off the decimals, does not round)
print(float(3))                       # 3.0
print(int("42") + 1)                  # 43
print(float("3.5") + 1)               # 4.5
# print(int("3.5"))                   # ValueError if you uncomment this
print(int(float("3.5")))              # 3

# Numbers - Rounding
print(round(3.14159, 2))              # 3.14
print(round(3.7))                     # 4
print(round(2.5))                     # 2 (exact halves go to the even number)
print(round(3.5))                     # 4

# Numbers - Useful Built-in Functions
print(abs(-7))                        # 7 (distance from zero)
print(min(4, 9, 2))                   # 2
print(max(4, 9, 2))                   # 9
print(sum([4, 9, 2]))                 # 15

# Numbers - The math Module
import math                           # imports usually go at the top of a file

print(math.pi)                        # 3.141592653589793
print(math.sqrt(16))                  # 4.0
print(math.floor(3.7))                # 3 (always down)
print(math.ceil(3.2))                 # 4 (always up)

# Numbers - Formatting with f-strings
price = 19.99
quantity = 3
total = price * quantity
print(f"Total: ${total:.2f}")         # Total: $59.97
print(f"{0.256:.1%}")                 # 25.6%
