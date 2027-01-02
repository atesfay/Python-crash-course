# 9-12. Multiple Modules
# Keep User in user.py, and Privileges and Admin in admin.py.
# admin.py imports User by itself, so this file only needs Admin.

from admin import Admin

my_admin = Admin("Omar", "Khalil", 25, "Cairo")
my_admin.describe_user()
my_admin.privileges.show_privileges()

# OUTPUT
# Name: Omar Khalil
# Age: 25
# City: Cairo
# Privileges:
# - can add post
# - can delete post
# - can ban user
