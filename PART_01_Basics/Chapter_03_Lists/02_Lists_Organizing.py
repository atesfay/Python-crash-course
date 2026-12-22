# Lists - Sorting Permanently with sort()
cars = ["bmw", "audi", "toyota", "subaru"]
cars.sort()
print(cars)                           # ['audi', 'bmw', 'subaru', 'toyota']

cars.sort(reverse=True)
print(cars)                           # ['toyota', 'subaru', 'bmw', 'audi']

# Lists - Sorting Temporarily with sorted()
# sorted() returns a new list and leaves the original alone.
cars = ["bmw", "audi", "toyota", "subaru"]
print(sorted(cars))                   # ['audi', 'bmw', 'subaru', 'toyota']
print(sorted(cars, reverse=True))     # ['toyota', 'subaru', 'bmw', 'audi']
print(cars)                           # ['bmw', 'audi', 'toyota', 'subaru'] (unchanged)

# Lists - A Common Mistake with sort()
# sort() changes the list and returns None, so don't assign its result.
result = cars.sort()
print(result)                         # None
print(cars)                           # ['audi', 'bmw', 'subaru', 'toyota']

# Lists - Capital Letters Sort First
names = ["bob", "Alice", "Zoe", "carol"]
print(sorted(names))                  # ['Alice', 'Zoe', 'bob', 'carol']
print(sorted(names, key=str.lower))   # ['Alice', 'bob', 'carol', 'Zoe'] (ignores case)

# Lists - Reversing the Order
# reverse() does not sort. It only flips the current order.
cars = ["bmw", "audi", "toyota", "subaru"]
cars.reverse()
print(cars)                           # ['subaru', 'toyota', 'audi', 'bmw']
cars.reverse()                        # reverse again to get the original order back
print(cars)                           # ['bmw', 'audi', 'toyota', 'subaru']

# Lists - Lists of Numbers
scores = [88, 95, 70, 100]
print(sorted(scores))                 # [70, 88, 95, 100]
print(min(scores))                    # 70
print(max(scores))                    # 100
print(sum(scores))                    # 353
print(sum(scores) / len(scores))      # 88.25 (the average)

# Lists - Numbers Stored as Text Sort Differently
print(sorted([10, 9, 100]))           # [9, 10, 100]
print(sorted(["10", "9", "100"]))     # ['10', '100', '9'] (compared letter by letter)

# Lists - Copying a List
# = does not copy. Both names point to the same list.
original = ["a", "b"]
same_list = original
same_list.append("c")
print(original)                       # ['a', 'b', 'c'] (this changed too!)

# copy() makes a separate list
original = ["a", "b"]
real_copy = original.copy()
real_copy.append("c")
print(original)                       # ['a', 'b']
print(real_copy)                      # ['a', 'b', 'c']

# Lists - Joining Two Lists
print([1, 2] + [3, 4])                # [1, 2, 3, 4]

# Example: A Shopping List
shopping = ["milk", "eggs", "bread"]
shopping.append("apples")
shopping.remove("eggs")
bought = shopping.pop(0)
shopping.sort()
print(f"Bought: {bought}")                          # Bought: milk
print(f"Still to buy: {', '.join(shopping)}")       # Still to buy: apples, bread
print(f"Items left: {len(shopping)}")               # Items left: 2
