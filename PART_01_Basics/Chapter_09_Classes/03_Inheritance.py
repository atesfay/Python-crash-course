# Inheritance - Building a Class from Another Class
# The child class gets everything from the parent class, and adds its own parts.


class Car:
    """A simple model of a car."""

    def __init__(self, make, model):
        """Store the facts about this car."""
        self.make = make
        self.model = model

    def description(self):
        """Return a neatly formatted name."""
        return f"{self.make} {self.model}".title()

    def fill_tank(self):
        """Fill the gas tank."""
        print("The tank is full.")


# Inheritance - An Object Inside an Object
# When part of a class grows, give that part its own class.
class Battery:
    """A simple model of a car battery."""

    def __init__(self, size=75):
        """Store the size of the battery in kWh."""
        self.size = size

    def describe(self):
        """Print the size of the battery."""
        print(f"This car has a {self.size}-kWh battery.")


class ElectricCar(Car):               # Car is the parent
    """A car that runs on electricity."""

    def __init__(self, make, model):
        """Set up the car first, then the electric part."""
        super().__init__(make, model)           # run the parent's __init__()
        self.battery = Battery()                # an object inside this object

    def charge(self):
        """Charge the car. Only electric cars have this method."""
        print("Charging...")

    def fill_tank(self):
        """Replace the parent's method with the same name."""
        print("This car doesn't have a gas tank!")


gas_car = Car("subaru", "outback")
electric_car = ElectricCar("nissan", "leaf")

# Inheritance - Using the Parent's Method
print(electric_car.description())     # Nissan Leaf (description() comes from Car)

# Inheritance - Using the Child's Own Method
electric_car.charge()                 # Charging...

# Inheritance - Replacing a Method (overriding)
gas_car.fill_tank()                   # The tank is full.
electric_car.fill_tank()              # This car doesn't have a gas tank!

# Inheritance - Using the Object Inside the Object
# Read it from left to right: the car, then its battery, then describe().
electric_car.battery.describe()       # This car has a 75-kWh battery.

# Inheritance - Checking What an Object Is
print(isinstance(electric_car, ElectricCar))     # True
print(isinstance(electric_car, Car))             # True (an electric car is a car)
print(isinstance(gas_car, ElectricCar))          # False

# Parent class, or an object inside?
#   "An electric car IS a car"         -> inheritance: class ElectricCar(Car)
#   "An electric car HAS a battery"    -> an object inside: self.battery
