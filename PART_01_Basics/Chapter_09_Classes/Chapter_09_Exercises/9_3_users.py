# 9-3. Users
# Make a class for users, and call both of its methods for several users.


class User:
    """A simple model of a user."""

    def __init__(self, first_name, last_name, age, city):
        """Store the facts about this user."""
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.city = city

    def describe_user(self):
        """Print a summary of the user."""
        print(f"\nName: {self.first_name} {self.last_name}")
        print(f"Age: {self.age}")
        print(f"City: {self.city}")

    def greet_user(self):
        """Print a personal greeting."""
        print(f"Welcome back, {self.first_name}!")


sara = User("Sara", "Haddad", 30, "Rome")
omar = User("Omar", "Khalil", 25, "Cairo")
lina = User("Lina", "Berg", 41, "Oslo")

for user in [sara, omar, lina]:
    user.describe_user()
    user.greet_user()

# OUTPUT
#
# Name: Sara Haddad
# Age: 30
# City: Rome
# Welcome back, Sara!
#
# Name: Omar Khalil
# Age: 25
# City: Cairo
# Welcome back, Omar!
#
# Name: Lina Berg
# Age: 41
# City: Oslo
# Welcome back, Lina!
