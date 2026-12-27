# 3-8. Seeing the World
# Show the difference between sorted(), reverse(), and sort().

places = ["Tokyo", "Cairo", "Paris", "Lima", "Sydney"]
print("Original order:")
print(places)

# sorted() returns a new list, so places does not change.
print("\nsorted(), alphabetical:")
print(sorted(places))
print("Still in the original order:")
print(places)

print("\nsorted(), reverse alphabetical:")
print(sorted(places, reverse=True))
print("Still in the original order:")
print(places)

# reverse() changes the list itself. It flips the order and does not sort.
places.reverse()
print("\nAfter reverse():")
print(places)

places.reverse()
print("After reverse() again, back to the original order:")
print(places)

# sort() changes the list itself, so the original order is lost.
places.sort()
print("\nAfter sort():")
print(places)

places.sort(reverse=True)
print("After sort(reverse=True):")
print(places)

# OUTPUT
# Original order:
# ['Tokyo', 'Cairo', 'Paris', 'Lima', 'Sydney']
#
# sorted(), alphabetical:
# ['Cairo', 'Lima', 'Paris', 'Sydney', 'Tokyo']
# Still in the original order:
# ['Tokyo', 'Cairo', 'Paris', 'Lima', 'Sydney']
#
# sorted(), reverse alphabetical:
# ['Tokyo', 'Sydney', 'Paris', 'Lima', 'Cairo']
# Still in the original order:
# ['Tokyo', 'Cairo', 'Paris', 'Lima', 'Sydney']
#
# After reverse():
# ['Sydney', 'Lima', 'Paris', 'Cairo', 'Tokyo']
# After reverse() again, back to the original order:
# ['Tokyo', 'Cairo', 'Paris', 'Lima', 'Sydney']
#
# After sort():
# ['Cairo', 'Lima', 'Paris', 'Sydney', 'Tokyo']
# After sort(reverse=True):
# ['Tokyo', 'Sydney', 'Paris', 'Lima', 'Cairo']
