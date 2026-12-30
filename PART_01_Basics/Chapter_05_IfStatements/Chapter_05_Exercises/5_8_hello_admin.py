# 5-8. Hello Admin
# Greet each user after they log in, with a special message for the admin.

usernames = ["admin", "sara", "omar", "lina", "ben"]
for username in usernames:
    if username == "admin":
        print("Hello admin, would you like to see a status report?")
    else:
        print(f"Hello {username.title()}, thank you for logging in again.")

# OUTPUT
# Hello admin, would you like to see a status report?
# Hello Sara, thank you for logging in again.
# Hello Omar, thank you for logging in again.
# Hello Lina, thank you for logging in again.
# Hello Ben, thank you for logging in again.
