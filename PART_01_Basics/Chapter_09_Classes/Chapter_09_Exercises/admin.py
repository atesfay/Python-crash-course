"""The Privileges and Admin classes. Used by 9_12_multiple_modules.py."""

from user import User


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
