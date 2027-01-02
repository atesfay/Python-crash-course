# 9-11. Imported Admin
# Keep User, Privileges, and Admin in one module, and import Admin here.

from user_and_admin import Admin

my_admin = Admin("Sara", "Haddad", 30, "Rome")
my_admin.greet_user()
my_admin.privileges.show_privileges()

# OUTPUT
# Welcome back, Sara!
# Privileges:
# - can add post
# - can delete post
# - can ban user
