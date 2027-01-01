# Flexible Arguments - Any Number of Arguments with *
# The * collects all the arguments into a tuple.
def make_pizza(*toppings):
    """List the toppings of a pizza."""
    print(toppings)

make_pizza("pepperoni")                          # ('pepperoni',)
make_pizza("mushrooms", "peppers", "cheese")     # ('mushrooms', 'peppers', 'cheese')

# Flexible Arguments - Adding Numbers
def add_all(*numbers):
    """Return the sum of any number of values."""
    total = 0
    for number in numbers:
        total += number
    return total

print(add_all(1, 2))                  # 3
print(add_all(1, 2, 3, 4))            # 10
print(add_all())                      # 0

# Flexible Arguments - Mixing with Normal Parameters
# Normal parameters come first, and the * one takes the rest.
def order_pizza(size, *toppings):
    """Describe a pizza order."""
    print(f"A {size}-inch pizza with: {', '.join(toppings)}")

order_pizza(12, "olives")             # A 12-inch pizza with: olives
order_pizza(16, "ham", "pineapple")   # A 16-inch pizza with: ham, pineapple

# Flexible Arguments - Any Number of Keyword Arguments with **
# The ** collects name=value pairs into a dictionary.
def build_profile(first, last, **info):
    """Return a dictionary with everything we know about a user."""
    info["first"] = first
    info["last"] = last
    return info

user = build_profile("albert", "einstein", location="princeton", field="physics")
print(user)
# {'location': 'princeton', 'field': 'physics', 'first': 'albert', 'last': 'einstein'}

# Flexible Arguments - Sending a List as Separate Arguments
# A * in the call unpacks the list.
scores = [5, 10, 15]
print(add_all(*scores))               # 30 (same as add_all(5, 10, 15))

# You will often see the names *args and **kwargs in other people's code.
# They work the same way: the stars matter, not the names.
