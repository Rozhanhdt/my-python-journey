# 8-7. Album
# Write a function called make_album() that builds a dictionary describing
# a music album. The function should take in an artist name and an album title,
# and it should return a dictionary containing these two pieces of information.
# Use the function to make three dictionaries representing different albums.
# Print each return value to show that the dictionaries are storing the
# album information correctly.
# Use None to add an optional parameter to make_album() that allows you to
# store the number of songs on an album.


def make_album(artist, title, num_songs=None):
    """Build a dictionary describing a music album."""
    album = {'artist': artist.title(), 'title': title.title()}
    if num_songs:
        album['songs'] = num_songs
    return album


# Three dictionaries representing different albums
print(make_album('pink floyd', 'the dark side of the moon'))
print(make_album('daft punk', 'random access memories'))
print(make_album('nirvana', 'nevermind'))

# One with number of songs
print(make_album('coldplay', 'parachutes', num_songs=10))
