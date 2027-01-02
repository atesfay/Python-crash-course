# 9-9. Battery Upgrade
# Add a method that upgrades the battery of an electric car.


class Car:
    """A simple model of a car."""

    def __init__(self, make, model, year):
        """Store the facts about this car."""
        self.make = make
        self.model = model
        self.year = year

    def description(self):
        """Return a neatly formatted name."""
        return f"{self.year} {self.make} {self.model}".title()


class Battery:
    """A simple model of a battery for an electric car."""

    def __init__(self, battery_size=70):
        """Store the size of the battery in kWh."""
        self.battery_size = battery_size

    def get_range(self):
        """Print how far the car can go."""
        if self.battery_size >= 85:
            miles = 270
        else:
            miles = 240
        print(f"This car can go about {miles} miles on a full charge.")

    def upgrade_battery(self):
        """Make the battery 85 kWh, unless it is already that big."""
        if self.battery_size < 85:
            self.battery_size = 85
            print("The battery is now 85 kWh.")
        else:
            print("The battery is already upgraded.")


class ElectricCar(Car):
    """A car that runs on electricity."""

    def __init__(self, make, model, year):
        """Set up the car first, then make a Battery object."""
        super().__init__(make, model, year)
        self.battery = Battery()


my_car = ElectricCar("tesla", "model s", 2016)
print(my_car.description())

my_car.battery.get_range()
my_car.battery.upgrade_battery()
my_car.battery.get_range()

# A second upgrade changes nothing.
my_car.battery.upgrade_battery()

# OUTPUT
# 2016 Tesla Model S
# This car can go about 240 miles on a full charge.
# The battery is now 85 kWh.
# This car can go about 270 miles on a full charge.
# The battery is already upgraded.
