# 6-11. Cities
# Store a dictionary of facts for each city, inside one big dictionary.

cities = {
    "tokyo": {
        "country": "japan",
        "population": 14_000_000,
        "fact": "It used to be called Edo.",
    },
    "cairo": {
        "country": "egypt",
        "population": 10_000_000,
        "fact": "It is close to the pyramids of Giza.",
    },
    "lima": {
        "country": "peru",
        "population": 10_000_000,
        "fact": "It is on the coast of the Pacific Ocean.",
    },
}

# city is the key, and facts is the inner dictionary.
for city, facts in cities.items():
    print(f"\n{city.title()}")
    print(f"\tCountry: {facts['country'].title()}")
    print(f"\tPopulation: about {facts['population']:,}")
    print(f"\tFact: {facts['fact']}")

# OUTPUT
#
# Tokyo
# 	Country: Japan
# 	Population: about 14,000,000
# 	Fact: It used to be called Edo.
#
# Cairo
# 	Country: Egypt
# 	Population: about 10,000,000
# 	Fact: It is close to the pyramids of Giza.
#
# Lima
# 	Country: Peru
# 	Population: about 10,000,000
# 	Fact: It is on the coast of the Pacific Ocean.
