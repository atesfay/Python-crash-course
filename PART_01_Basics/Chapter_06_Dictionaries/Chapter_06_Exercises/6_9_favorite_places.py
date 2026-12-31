# 6-9. Favorite Places
# Store one to three favorite places for each person, and print them all.

favorite_places = {
    "sara": ["the beach", "rome", "the library"],
    "omar": ["the mountains"],
    "lina": ["paris", "the park"],
}

# The outer loop goes through the people. The inner loop goes through the places.
for name, places in favorite_places.items():
    print(f"\n{name.title()} likes these places:")
    for place in places:
        print(f"- {place.title()}")

# OUTPUT
#
# Sara likes these places:
# - The Beach
# - Rome
# - The Library
#
# Omar likes these places:
# - The Mountains
#
# Lina likes these places:
# - Paris
# - The Park
