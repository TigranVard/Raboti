"""Задание 9. Playlist: контейнерные протоколы."""


class Track:
    """Музыкальный трек."""

    def __init__(self, title, artist):
        self.title = title
        self.artist = artist

    def __str__(self):
        return f"{self.artist} — {self.title}"


class Playlist:
    """Плейлист, поддерживающий протокол последовательности."""

    def __init__(self, name):
        self.name = name
        self._tracks = []

    def add(self, track):
        self._tracks.append(track)

    def __len__(self):
        return len(self._tracks)

    def __getitem__(self, index):
        # Делегирование списку автоматически поддерживает срезы, отрицательные индексы и цикл for
        return self._tracks[index]

    def __add__(self, other):
        if not isinstance(other, Playlist):
            return NotImplemented
        merged = Playlist(f"{self.name} + {other.name}")
        for t in self._tracks + other._tracks:
            merged.add(t)
        return merged

    def __str__(self):
        return f"Плейлист '{self.name}' ({len(self)} трек.)"


if __name__ == "__main__":
    p1 = Playlist("Рок")
    p1.add(Track("Звезда по имени Солнце", "Кино"))
    p1.add(Track("Лесник", "Король и Шут"))

    p2 = Playlist("Классика")
    p2.add(Track("Времена года", "Вивальди"))

    combined = p1 + p2
    print(combined)
    print("Длина:", len(combined))
    print("Первый трек:", combined[0])
    print("Последний трек:", combined[-1])

    print("Перебор циклом for:")
    for track in combined:
        print(" -", track)
