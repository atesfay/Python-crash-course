# 6-5. Rivers
# Store three rivers and a country each one runs through, then use three loops.

rivers = {
    "nile": "egypt",
    "amazon": "brazil",
    "danube": "austria",
}

# Keys and values together
for river, country in rivers.items():
    print(f"The {river.title()} runs through {country.title()}.")

# Keys only
print("\nRivers:")
for river in rivers.keys():
    print(f"- {river.title()}")

# Values only
print("\nCountries:")
for country in rivers.values():
    print(f"- {country.title()}")

# OUTPUT
# The Nile runs through Egypt.
# The Amazon runs through Brazil.
# The Danube runs through Austria.
#
# Rivers:
# - Nile
# - Amazon
# - Danube
#
# Countries:
# - Egypt
# - Brazil
# - Austria

# Nested loop version
print("\nNested loop version:")
for river, country in rivers.items():
    print(f"The {river.title()} runs through {country.title()}.")
 