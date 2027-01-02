# 9-6. Ice Cream Stand
# Make a special kind of restaurant that also has a list of flavors.


class Restaurant:
    """A simple model of a restaurant."""

    def __init__(self, restaurant_name, cuisine_type):
        """Store the name and the kind of food."""
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        self.number_served = 0

    def describe_restaurant(self):
        """Print a sentence about the restaurant."""
        print(f"{self.restaurant_name} serves {self.cuisine_type}.")

    def open_restaurant(self):
        """Say that the restaurant is open."""
        print(f"{self.restaurant_name} is open!")


class IceCreamStand(Restaurant):
    """A restaurant that sells ice cream."""

    def __init__(self, restaurant_name, flavors):
        """Set up the restaurant first, then store the flavors."""
        super().__init__(restaurant_name, "ice cream")
        self.flavors = flavors

    def show_flavors(self):
        """Print every flavor."""
        print("Flavors:")
        for flavor in self.flavors:
            print(f"- {flavor}")


stand = IceCreamStand("Snow Day", ["vanilla", "chocolate", "mango"])
stand.describe_restaurant()  # from Restaurant
stand.open_restaurant()      # from Restaurant
stand.show_flavors()         # only in IceCreamStand

# OUTPUT
# Snow Day serves ice cream.
# Snow Day is open!
# Flavors:
# - vanilla
# - chocolate
# - mango
