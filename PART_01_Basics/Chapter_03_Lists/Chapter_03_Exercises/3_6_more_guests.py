# 3-6. More Guests
# Add three guests with insert() and append(), then invite everyone.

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
