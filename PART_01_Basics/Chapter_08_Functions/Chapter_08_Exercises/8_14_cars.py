# 8-14. Cars
# Store a car's manufacturer, model, and any other facts in a dictionary.

def make_car(manufacturer, model, **options):
    """Return a dictionary that describes a car."""
    car = {"manufacturer": manufacturer, "model": model}
    for key, value in options.items():
        car[key] = value
    return car

car = make_car("subaru", "outback", color="blue", tow_package=True)
print(car)

# Another car can have completely different facts.
car = make_car("tesla", "model 3", doors=4)
print(car)

# OUTPUT
# {'manufacturer': 'subaru', 'model': 'outback', 'color': 'blue', 'tow_package': True}
# {'manufacturer': 'tesla', 'model': 'model 3', 'doors': 4}
