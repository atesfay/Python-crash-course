# 8-6. City Names
# Write a function that returns a city and its country, such as Santiago, Chile.

def city_country(city, country):
    """Return a city and its country as neatly formatted text."""
    return f"{city.title()}, {country.title()}"

print(city_country("santiago", "chile"))
print(city_country("cairo", "egypt"))

# You can also save the returned value and use it later.
place = city_country("tokyo", "japan")
print(place)

# OUTPUT
# Santiago, Chile
# Cairo, Egypt
# Tokyo, Japan
