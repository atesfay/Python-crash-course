# 8-8. User Albums
# Use make_album() from 8-7 in a loop that asks the user for albums.


def make_album(artist, title, tracks=None):
    """Return a dictionary with an album's artist, title, and maybe tracks."""
    album = {"artist": artist.title(), "title": title.title()}
    if tracks is not None:
        album["tracks"] = tracks
    return album


print("Enter 'quit' at any time to stop.")

while True:
    artist = input("\nWho is the artist? ")
    if artist == "quit":
        break

    title = input("What is the title of the album? ")
    if title == "quit":
        break

    album = make_album(artist, title)
    print(album)

print("\nThanks for your albums!")

# OUTPUT (example)
# Enter 'quit' at any time to stop.
#
# Who is the artist? adele
# What is the title of the album? 21
# {'artist': 'Adele', 'title': '21'}
#
# Who is the artist? quit
#
# Thanks for your albums!
