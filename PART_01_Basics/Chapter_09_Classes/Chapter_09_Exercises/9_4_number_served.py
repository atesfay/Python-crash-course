# 9-4. Number Served
# Add a count of customers to the Restaurant class from 9-1.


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


restaurant = Restaurant("Blue Olive", "Greek")
print(f"At the start: {restaurant.number_served}")

# Change the value directly.
restaurant.number_served = 12
print(f"Changed directly: {restaurant.number_served}")

# Replace the value with a method.
restaurant.set_number_served(50)
print(f"After set_number_served(50): {restaurant.number_served}")

# Add to the value with a method.
restaurant.increment_number_served(30)
print(f"After increment_number_served(30): {restaurant.number_served}")

# OUTPUT
# At the start: 0
# Changed directly: 12
# After set_number_served(50): 50
# After increment_number_served(30): 80
