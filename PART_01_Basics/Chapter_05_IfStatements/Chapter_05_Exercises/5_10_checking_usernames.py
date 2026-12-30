# 5-10. Checking Usernames
# Make sure every new username is different from the current ones.

current_users = ["admin", "sara", "omar", "Lina", "ben"]
new_users = ["SARA", "maria", "lina", "david", "yuki"]

# Make a lowercase copy, so that "SARA" and "sara" count as the same name.
current_users_lower = [user.lower() for user in current_users]

for new_user in new_users:
    if new_user.lower() in current_users_lower:
        print(f"Sorry, {new_user} is taken. Please enter a new username.")
    else:
        print(f"{new_user} is available.")

# OUTPUT
# Sorry, SARA is taken. Please enter a new username.
# maria is available.
# Sorry, lina is taken. Please enter a new username.
# david is available.
# yuki is available.
