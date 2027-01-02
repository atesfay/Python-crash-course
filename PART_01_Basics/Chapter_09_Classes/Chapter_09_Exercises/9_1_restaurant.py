# 9-1. Restaurant
# Make a class with two attributes and two methods, and use each of them.


class Restaurant:
    """A simple model of a restaurant."""

    def __init__(self, restaurant_name, cuisine_type):
        """Store the name and the kind of food."""
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type

    def describe_restaurant(self):
        """Print a sentence about the restaurant."""
        print(f"{self.restaurant_name} serves {self.cuisine_type} food.")

    def open_restaurant(self):
        """Say that the restaurant is open."""
        print(f"{self.restaurant_name} is open!")


restaurant = Restaurant("Blue Olive", "Greek")

# Attributes have no brackets.
print(restaurant.restaurant_name)
print(restaurant.cuisine_type)

# Methods have brackets.
restaurant.describe_restaurant()
restaurant.open_restaurant()

# OUTPUT
# Blue Olive
# Greek
# Blue Olive serves Greek food.
# Blue Olive is open!
