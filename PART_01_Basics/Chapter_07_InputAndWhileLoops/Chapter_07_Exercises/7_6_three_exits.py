# 7-6. Three Exits
# Write the pizza toppings program from 7-4 with three ways to stop the loop.

prompt = "Enter a pizza topping, or 'quit' to go on: "

# Exit 1: a test in the while statement
print("--- 1. Test in the while statement ---")
topping = ""
while topping != "quit":
    topping = input(prompt)
    if topping != "quit":
        print(f"I'll add {topping} to your pizza.")

# Exit 2: an active variable (a flag)
print("\n--- 2. Active variable ---")
active = True
while active:
    topping = input(prompt)
    if topping == "quit":
        active = False
    else:
        print(f"I'll add {topping} to your pizza.")

# Exit 3: a break statement
print("\n--- 3. Break statement ---")
while True:
    topping = input(prompt)
    if topping == "quit":
        break
    print(f"I'll add {topping} to your pizza.")

# OUTPUT (example)
# --- 1. Test in the while statement ---
# Enter a pizza topping, or 'quit' to go on: onions
# I'll add onions to your pizza.
# Enter a pizza topping, or 'quit' to go on: quit
#
# --- 2. Active variable ---
# Enter a pizza topping, or 'quit' to go on: olives
# I'll add olives to your pizza.
# Enter a pizza topping, or 'quit' to go on: quit
#
# --- 3. Break statement ---
# Enter a pizza topping, or 'quit' to go on: peppers
# I'll add peppers to your pizza.
# Enter a pizza topping, or 'quit' to go on: quit
