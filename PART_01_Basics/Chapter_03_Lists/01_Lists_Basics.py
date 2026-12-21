# Lists - What Is a List?
# A list stores several items in order, inside square brackets.
bicycles = ["trek", "cannondale", "redline", "specialized"]
print(bicycles)                       # ['trek', 'cannondale', 'redline', 'specialized']

# Lists - Accessing Items (counting starts at 0)
print(bicycles[0])                    # trek (first item)
print(bicycles[1])                    # cannondale (second item)
print(bicycles[-1])                   # specialized (last item)
print(bicycles[-2])                   # redline (second from the end)

# Lists - Using an Item Like Any Other Variable
print(bicycles[0].title())            # Trek
print(f"My first bicycle was a {bicycles[0].title()}.")

# Lists - Length
print(len(bicycles))                  # 4

# Lists - Changing an Item (unlike strings, lists can be changed in place)
motorcycles = ["honda", "yamaha", "suzuki"]
motorcycles[0] = "ducati"
print(motorcycles)                    # ['ducati', 'yamaha', 'suzuki']

# Lists - Adding Items
motorcycles.append("honda")           # adds to the end
print(motorcycles)                    # ['ducati', 'yamaha', 'suzuki', 'honda']

motorcycles.insert(0, "bmw")          # adds at a position; the rest move right
print(motorcycles)                    # ['bmw', 'ducati', 'yamaha', 'suzuki', 'honda']

motorcycles.extend(["ktm", "vespa"])  # adds every item from another list
print(motorcycles)                    # ['bmw', 'ducati', 'yamaha', 'suzuki', 'honda', 'ktm', 'vespa']

# Lists - Starting Empty and Building Up
colors = []
colors.append("red")
colors.append("green")
print(colors)                         # ['red', 'green']

# Lists - Removing Items
motorcycles = ["honda", "yamaha", "suzuki", "ducati", "bmw"]

del motorcycles[0]                    # del: remove by position
print(motorcycles)                    # ['yamaha', 'suzuki', 'ducati', 'bmw']

last = motorcycles.pop()              # pop(): remove the last item and keep it
print(last)                           # bmw
print(motorcycles)                    # ['yamaha', 'suzuki', 'ducati']

first = motorcycles.pop(0)            # pop(0): remove the first item and keep it
print(first)                          # yamaha
print(motorcycles)                    # ['suzuki', 'ducati']

motorcycles.remove("ducati")          # remove(): remove by value
print(motorcycles)                    # ['suzuki']

# remove() only removes the FIRST match
numbers = [1, 2, 3, 2]
numbers.remove(2)
print(numbers)                        # [1, 3, 2]

# Which one should I use?
#   I know the position, and I don't need the item  -> del
#   I know the position, and I want to use the item -> pop()
#   I know the value                                -> remove()

# Lists - Finding Items
pets = ["dog", "cat", "fish", "cat"]
print("cat" in pets)                  # True
print("bird" in pets)                 # False
print("bird" not in pets)             # True
print(pets.index("cat"))              # 1 (position of the first match)
print(pets.count("cat"))              # 2

# Lists - Index Errors
# This list has 3 items, so the positions are 0, 1 and 2. There is no 3.
# try/except catches the error (you will learn more about it in a later chapter).
fruits = ["apple", "banana", "cherry"]
try:
    print(fruits[3])
except IndexError as error:
    print(f"IndexError: {error}")     # IndexError: list index out of range

# fruits[-1] always gives the last item, unless the list is empty
print(fruits[-1])                     # cherry
