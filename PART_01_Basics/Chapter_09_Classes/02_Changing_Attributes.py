# Attributes - A Default Value
# An attribute can start with a value that you don't pass in.


class Car:
    """A simple model of a car."""

    def __init__(self, make, model, year):
        """Store the facts about this car."""
        self.make = make
        self.model = model
        self.year = year
        self.odometer = 0             # every new car starts at 0

    def description(self):
        """Return a neatly formatted name."""
        return f"{self.year} {self.make} {self.model}".title()

    def read_odometer(self):
        """Print the car's mileage."""
        print(f"This car has {self.odometer} miles on it.")

    def update_odometer(self, mileage):
        """Set the odometer, but never roll it back."""
        if mileage >= self.odometer:
            self.odometer = mileage
        else:
            print("You can't roll back an odometer!")

    def drive(self, miles):
        """Add miles to the odometer."""
        self.odometer += miles


my_car = Car("audi", "a4", 2016)
print(my_car.description())           # 2016 Audi A4
my_car.read_odometer()                # This car has 0 miles on it.

# Attributes - Changing a Value: 1. Directly
my_car.odometer = 23
my_car.read_odometer()                # This car has 23 miles on it.

# Attributes - Changing a Value: 2. With a Method That Sets It
# The method can check the value first, so this way is safer.
my_car.update_odometer(100)
my_car.read_odometer()                # This car has 100 miles on it.
my_car.update_odometer(50)            # You can't roll back an odometer!
my_car.read_odometer()                # This car has 100 miles on it.

# Attributes - Changing a Value: 3. With a Method That Adds to It
my_car.drive(25)
my_car.read_odometer()                # This car has 125 miles on it.

# Attributes - Two Names, One Object
# = does not copy an object, just as it does not copy a list.
same_car = my_car
same_car.drive(75)
my_car.read_odometer()                # This car has 200 miles on it.
