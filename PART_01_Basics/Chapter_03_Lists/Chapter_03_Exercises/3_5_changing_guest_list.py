# 3-5. Changing Guest List
# One guest can't make it, so invite someone else and send new invitations.

guests = ["Ada Lovelace", "Albert Einstein", "Marie Curie"]
print(f"Dear {guests[0]}, please join me for dinner.")
print(f"Dear {guests[1]}, please join me for dinner.")
print(f"Dear {guests[2]}, please join me for dinner.")

# One guest can't come, so replace that name in the list.
print(f"\nUnfortunately, {guests[1]} can't make it to dinner.\n")
guests[1] = "Nelson Mandela"
print(f"Dear {guests[0]}, please join me for dinner.")
print(f"Dear {guests[1]}, please join me for dinner.")
print(f"Dear {guests[2]}, please join me for dinner.")

# OUTPUT
# Dear Ada Lovelace, please join me for dinner.
# Dear Albert Einstein, please join me for dinner.
# Dear Marie Curie, please join me for dinner.
#
# Unfortunately, Albert Einstein can't make it to dinner.
#
# Dear Ada Lovelace, please join me for dinner.
# Dear Nelson Mandela, please join me for dinner.
# Dear Marie Curie, please join me for dinner.
