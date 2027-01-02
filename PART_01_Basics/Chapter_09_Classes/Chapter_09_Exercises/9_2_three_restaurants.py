# 9-2. Three Restaurants
# Use the class from 9-1 to make three different restaurants.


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


# One class, three objects. Each one keeps its own values.
restaurant_1 = Restaurant("Blue Olive", "Greek")
restaurant_2 = Restaurant("Casa Luna", "Mexican")
restaurant_3 = Restaurant("Little Tokyo", "Japanese")

restaurant_1.describe_restaurant()
restaurant_2.describe_restaurant()
restaurant_3.describe_restaurant()

# OUTPUT
# Blue Olive serves Greek food.
# Casa Luna serves Mexican food.
# Little Tokyo serves Japanese food.
