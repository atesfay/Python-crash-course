# 9-5. Login Attempts
# Add a count of login attempts to the User class from 9-3.


class User:
    """A simple model of a user."""

    def __init__(self, first_name, last_name, age, city):
        """Store the facts about this user."""
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.city = city
        self.login_attempts = 0

    def describe_user(self):
        """Print a summary of the user."""
        print(f"\nName: {self.first_name} {self.last_name}")
        print(f"Age: {self.age}")
        print(f"City: {self.city}")

    def greet_user(self):
        """Print a personal greeting."""
        print(f"Welcome back, {self.first_name}!")

    def increment_login_attempts(self):
        """Add 1 to the number of login attempts."""
        self.login_attempts += 1

    def reset_login_attempts(self):
        """Set the number of login attempts back to 0."""
        self.login_attempts = 0


user = User("Sara", "Haddad", 30, "Rome")

user.increment_login_attempts()
user.increment_login_attempts()
user.increment_login_attempts()
print(f"Login attempts: {user.login_attempts}")

user.reset_login_attempts()
print(f"After the reset: {user.login_attempts}")

# OUTPUT
# Login attempts: 3
# After the reset: 0
