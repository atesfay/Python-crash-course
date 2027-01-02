"""Three classes for users. Used by 9_11_imported_admin.py."""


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
        print(f"Name: {self.first_name} {self.last_name}")
        print(f"Age: {self.age}")
        print(f"City: {self.city}")

    def greet_user(self):
        """Print a personal greeting."""
        print(f"Welcome back, {self.first_name}!")


class Privileges:
    """The things an admin is allowed to do."""

    def __init__(self):
        """Store the list of privileges."""
        self.privileges = ["can add post", "can delete post", "can ban user"]

    def show_privileges(self):
        """Print every privilege."""
        print("Privileges:")
        for privilege in self.privileges:
            print(f"- {privilege}")


class Admin(User):
    """A user who can manage the website."""

    def __init__(self, first_name, last_name, age, city):
        """Set up the user first, then make a Privileges object."""
        super().__init__(first_name, last_name, age, city)
        self.privileges = Privileges()
