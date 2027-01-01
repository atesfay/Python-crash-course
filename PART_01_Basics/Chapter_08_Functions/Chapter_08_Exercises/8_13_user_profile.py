# 8-13. User Profile
# Build a profile with a name and any other facts about a person.

def build_profile(first, last, **user_info):
    """Return a dictionary with everything we know about a user."""
    profile = {"first_name": first, "last_name": last}
    for key, value in user_info.items():
        profile[key] = value
    return profile

# ** collects the last three arguments into the user_info dictionary.
user = build_profile("sara", "haddad",
                     city="rome",
                     job="teacher",
                     hobby="chess")

for key, value in user.items():
    print(f"{key}: {value}")

# OUTPUT
# first_name: sara
# last_name: haddad
# city: rome
# job: teacher
# hobby: chess
