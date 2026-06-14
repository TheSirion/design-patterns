"""
Iterator
========

Intencao:
    Percorrer os elementos de uma colecao sem expor sua estrutura interna.

Exemplo:
    Uma playlist oferece iteracao pelas musicas sem o codigo externo acessar a
    lista diretamente.
"""


class Playlist:
    def __init__(self, name):
        self.name = name
        self._songs = []

    def add(self, song):
        self._songs.append(song)

    def __iter__(self):
        return PlaylistIterator(self._songs)


class PlaylistIterator:
    def __init__(self, songs):
        self.songs = songs
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index >= len(self.songs):
            raise StopIteration

        song = self.songs[self.index]
        self.index += 1
        return song


if __name__ == "__main__":
    playlist = Playlist("Foco")
    playlist.add("Intro")
    playlist.add("Deep Work")
    playlist.add("Finale")

    for song in playlist:
        print(song)
