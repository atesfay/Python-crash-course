# 9-7. Admin
# Make a special kind of user that also has a list of privileges.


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


class Admin(User):
    """A user who can manage the website."""

    def __init__(self, first_name, last_name, age, city):
        """Set up the user first, then store the privileges."""
        super().__init__(first_name, last_name, age, city)
        self.privileges = ["can add post", "can delete post", "can ban user"]

    def show_privileges(self):
        """Print everything this admin is allowed to do."""
        print("Privileges:")
        for privilege in self.privileges:
            print(f"- {privilege}")


admin = Admin("Sara", "Haddad", 30, "Rome")
admin.greet_user()       # from User
admin.show_privileges()  # only in Admin

# OUTPUT
# Welcome back, Sara!
# Privileges:
# - can add post
# - can delete post
# - can ban user
