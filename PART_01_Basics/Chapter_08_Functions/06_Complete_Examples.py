# Complete examples that combine functions with what you already know.
# Guess what each part prints before you run the file.

# Example 1: Tip Calculator
# Uses: a default value, return
print("--- 1. Tip ---")
def total_with_tip(bill, percent=15):
    """Return a bill with the tip added."""
    return bill + bill * percent / 100

print(f"${total_with_tip(40):.2f}")              # $46.00
print(f"${total_with_tip(40, percent=20):.2f}")  # $48.00

# Example 2: Temperature Converter
# Uses: two functions that undo each other
print("\n--- 2. Temperature ---")
def to_fahrenheit(celsius):
    """Convert Celsius to Fahrenheit."""
    return celsius * 9 / 5 + 32

def to_celsius(fahrenheit):
    """Convert Fahrenheit to Celsius."""
    return (fahrenheit - 32) * 5 / 9

print(to_fahrenheit(25))                         # 77.0
print(to_celsius(77))                            # 25.0

# Example 3: Counting Vowels
# Uses: a loop inside a function
print("\n--- 3. Vowels ---")
def count_vowels(text):
    """Return the number of vowels in a text."""
    count = 0
    for letter in text.lower():
        if letter in "aeiou":
            count += 1
    return count

print(count_vowels("Hello World"))               # 3

# Example 4: Palindromes
# Uses: returning True or False, slices
print("\n--- 4. Palindromes ---")
def is_palindrome(word):
    """Return True if a word reads the same backward."""
    word = word.lower()
    return word == word[::-1]

for word in ["Level", "python"]:
    print(f"{word}: {is_palindrome(word)}")      # Level: True, python: False

# Example 5: Letter Grades
# Uses: return instead of a long if-elif-else chain
print("\n--- 5. Grades ---")
def letter_grade(score):
    """Return the letter grade for a score."""
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    return "F"

grades = {"ana": 93, "ben": 71, "cy": 55}
for name, score in grades.items():
    print(f"{name.title()}: {letter_grade(score)}")      # Ana: A, Ben: C, Cy: F

# Example 6: Word Counter
# Uses: returning a dictionary
print("\n--- 6. Word Count ---")
def count_words(text):
    """Return a dictionary of words and how often they appear."""
    counts = {}
    for word in text.lower().split():
        counts[word] = counts.get(word, 0) + 1
    return counts

print(count_words("The cat and the dog"))        # {'the': 2, 'cat': 1, 'and': 1, 'dog': 1}

# Example 7: Shopping Cart
# Uses: functions that work together, a dictionary
print("\n--- 7. Cart ---")
def add_to_cart(cart, item, price, quantity=1):
    """Add an item to the cart."""
    cart[item] = {"price": price, "quantity": quantity}

def cart_total(cart):
    """Return the total cost of the cart."""
    total = 0
    for details in cart.values():
        total += details["price"] * details["quantity"]
    return total

def show_cart(cart):
    """Print each item and the total."""
    for item, details in cart.items():
        print(f"{details['quantity']} x {item}")
    print(f"Total: ${cart_total(cart):.2f}")

cart = {}
add_to_cart(cart, "bread", 2.50)
add_to_cart(cart, "apple", 0.50, quantity=6)
show_cart(cart)                                  # 1 x bread, 6 x apple, Total: $5.50

# Practice: change the code above, then run it again
# 1. Example 1: split the bill. Add a parameter for the number of people.
# 2. Example 3: write count_letter(text, letter), which counts any letter.
# 3. Example 4: make "Never odd or even" count too. Hint: replace(" ", "").
# 4. Example 5: add a "D" grade for scores from 60 to 69.
# 5. Example 7: write remove_from_cart(cart, item). What if the item is missing?
