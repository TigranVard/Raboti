"""Задание 18. Плейлист-проект."""

from task_09 import Playlist as BasePlaylist
from task_10 import Duration


class Track:
    """Музыкальный трек с длительностью."""

    def __init__(self, title, artist, duration):
        self.title = title
        self.artist = artist
        self.duration = duration

    def __str__(self):
        return f"{self.artist} — {self.title} ({self.duration})"


class Playlist(BasePlaylist):
    """Плейлист с подсчётом общей длительности и сортировкой треков."""

    def __add__(self, other):
        if not isinstance(other, Playlist):
            return NotImplemented
        merged = Playlist(f"{self.name} + {other.name}")
        for t in self._tracks + other._tracks:
            merged.add(t)
        return merged

    def total_duration(self):
        total = Duration(0, 0)
        for track in self._tracks:
            total = total + track.duration
        return total

    def sorted_by_duration(self):
        # Использует перегруженный оператор __lt__ класса Duration
        return sorted(self._tracks, key=lambda t: t.duration)


if __name__ == "__main__":
    pl1 = Playlist("Утро")
    pl1.add(Track("Трек А", "Исполнитель 1", Duration(3, 45)))
    pl1.add(Track("Трек Б", "Исполнитель 2", Duration(2, 15)))
    pl1.add(Track("Трек В", "Исполнитель 1", Duration(4, 30)))
    pl1.add(Track("Трек Г", "Исполнитель 3", Duration(3, 10)))

    pl2 = Playlist("Вечер")
    pl2.add(Track("Трек Д", "Исполнитель 4", Duration(5, 0)))

    full_pl = pl1 + pl2
    print(full_pl)
    print("Общая длительность:", full_pl.total_duration())
    print("\nТреки по возрастанию длительности:")
    for t in full_pl.sorted_by_duration():
        print(" -", t)
