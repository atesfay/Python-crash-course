# 2-7. Stripping Names
# Print a name with whitespace around it, then strip it in three ways.
# The [ and ] are only there to show where the whitespace starts and ends.

name = "\t\nAda Lovelace\t\n"

print("With whitespace:")
print(f"[{name}]")

print("\nlstrip() removes the left side:")
print(f"[{name.lstrip()}]")

print("\nrstrip() removes the right side:")
print(f"[{name.rstrip()}]")

print("\nstrip() removes both sides:")
print(f"[{name.strip()}]")

## OUTPUT
'''
With whitespace:
[
Ada Lovelace
]

lstrip() removes the left side:
[Ada Lovelace
]

rstrip() removes the right side:
[
Ada Lovelace]

strip() removes both sides:
[Ada Lovelace]

'''