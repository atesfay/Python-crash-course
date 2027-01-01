# 8-5. Cities
# Write a function that says which country a city is in, with a default country.

def describe_city(city, country="iceland"):
    """Print a sentence about where a city is."""
    print(f"{city.title()} is in {country.title()}.")

describe_city("reykjavik")
describe_city("akureyri")
describe_city("paris", "france")  # not in the default country

# OUTPUT
# Reykjavik is in Iceland.
# Akureyri is in Iceland.
# Paris is in France.
