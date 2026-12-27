# 3-7. Shrinking Guest List
# Only two guests can come, so remove the others one at a time.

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

# A bigger table means room for three more guests.
print("\nGood news! I found a bigger dinner table.\n")
guests.insert(0, "Grace Hopper")     # beginning
guests.insert(2, "Alan Turing")      # middle
guests.append("Katherine Johnson")   # end
print(f"Dear {guests[0]}, please join me for dinner.")
print(f"Dear {guests[1]}, please join me for dinner.")
print(f"Dear {guests[2]}, please join me for dinner.")
print(f"Dear {guests[3]}, please join me for dinner.")
print(f"Dear {guests[4]}, please join me for dinner.")
print(f"Dear {guests[5]}, please join me for dinner.")

# The new table won't arrive in time, so there is space for only two guests.
print("\nBad news: I can invite only two people for dinner.\n")

# pop() removes the last guest and gives back the name, so we can use it.
removed = guests.pop()
print(f"Sorry {removed}, I can't invite you to dinner.")

removed = guests.pop()
print(f"Sorry {removed}, I can't invite you to dinner.")

removed = guests.pop()
print(f"Sorry {removed}, I can't invite you to dinner.")

removed = guests.pop()
print(f"Sorry {removed}, I can't invite you to dinner.")

# These two guests are still invited.
print(f"\nDear {guests[0]}, you are still invited to dinner.")
print(f"Dear {guests[1]}, you are still invited to dinner.")

# Delete position 0 twice: after the first del, the other guest moves to 0.
del guests[0]
del guests[0]
print(f"\nGuest list: {guests}")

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
#
# Good news! I found a bigger dinner table.
#
# Dear Grace Hopper, please join me for dinner.
# Dear Ada Lovelace, please join me for dinner.
# Dear Alan Turing, please join me for dinner.
# Dear Nelson Mandela, please join me for dinner.
# Dear Marie Curie, please join me for dinner.
# Dear Katherine Johnson, please join me for dinner.
#
# Bad news: I can invite only two people for dinner.
#
# Sorry Katherine Johnson, I can't invite you to dinner.
# Sorry Marie Curie, I can't invite you to dinner.
# Sorry Nelson Mandela, I can't invite you to dinner.
# Sorry Alan Turing, I can't invite you to dinner.
#
# Dear Grace Hopper, you are still invited to dinner.
# Dear Ada Lovelace, you are still invited to dinner.
#
# Guest list: []
