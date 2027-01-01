# 8-7. Album
# Write a function that returns a dictionary describing a music album.

def make_album(artist, title, tracks=None):
    """Return a dictionary with an album's artist, title, and maybe tracks."""
    album = {"artist": artist.title(), "title": title.title()}
    if tracks is not None:
        album["tracks"] = tracks
    return album

print(make_album("bob marley", "exodus"))
print(make_album("adele", "21"))

# This album also stores the number of tracks.
print(make_album("michael jackson", "thriller", tracks=9))

# OUTPUT
# {'artist': 'Bob Marley', 'title': 'Exodus'}
# {'artist': 'Adele', 'title': '21'}
# {'artist': 'Michael Jackson', 'title': 'Thriller', 'tracks': 9}
