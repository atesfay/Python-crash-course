"""The Restaurant class. Used by 9_10_imported_restaurant.py."""


class Restaurant:
    """A simple model of a restaurant."""

    def __init__(self, restaurant_name, cuisine_type):
        """Store the name and the kind of food."""
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        self.number_served = 0  # every new restaurant starts at 0

    def describe_restaurant(self):
        """Print a sentence about the restaurant."""
        print(f"{self.restaurant_name} serves {self.cuisine_type} food.")

    def open_restaurant(self):
        """Say that the restaurant is open."""
        print(f"{self.restaurant_name} is open!")

    def set_number_served(self, number):
        """Set how many customers were served."""
        self.number_served = number

    def increment_number_served(self, number):
        """Add more customers to the total."""
        self.number_served += number
