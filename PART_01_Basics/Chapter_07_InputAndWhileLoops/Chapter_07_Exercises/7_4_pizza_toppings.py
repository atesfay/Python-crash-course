# 7-4. Pizza Toppings
# Keep asking for toppings until the user enters 'quit'.

prompt = "Enter a pizza topping, or 'quit' to finish: "

while True:
    topping = input(prompt)
    if topping == "quit":
        break
    print(f"I'll add {topping} to your pizza.")

# OUTPUT (example)
# Enter a pizza topping, or 'quit' to finish: mushrooms
# I'll add mushrooms to your pizza.
# Enter a pizza topping, or 'quit' to finish: olives
# I'll add olives to your pizza.
# Enter a pizza topping, or 'quit' to finish: quit
