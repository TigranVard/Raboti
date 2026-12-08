"""Задание 10. Duration: семантика времени."""


class Duration:
    """Длительность в минутах и секундах с нормализацией."""

    def __init__(self, minutes, seconds):
        total_sec = minutes * 60 + seconds
        if total_sec < 0:
            raise ValueError("Длительность не может быть отрицательной")
        self.minutes = total_sec // 60
        self.seconds = total_sec % 60

    def _to_seconds(self):
        return self.minutes * 60 + self.seconds

    def __add__(self, other):
        return Duration(0, self._to_seconds() + other._to_seconds())

    def __sub__(self, other):
        diff = self._to_seconds() - other._to_seconds()
        if diff < 0:
            raise ValueError("Результат вычитания длительностей отрицателен")
        return Duration(0, diff)

    def __eq__(self, other):
        if not isinstance(other, Duration):
            return NotImplemented
        return self._to_seconds() == other._to_seconds()

    def __lt__(self, other):
        return self._to_seconds() < other._to_seconds()

    def __str__(self):
        return f"{self.minutes}:{self.seconds:02d}"

    def __repr__(self):
        return f"Duration({self.minutes}, {self.seconds})"


if __name__ == "__main__":
    d1 = Duration(2, 50)
    d2 = Duration(1, 20)
    # Семантика интуитивна: сложение переносит 60 секунд в 1 минуту, как на часах
    print(f"{d1} + {d2} = {d1 + d2}")

    durations = [Duration(4, 10), Duration(1, 45), Duration(3, 5), Duration(2, 50)]
    print("Отсортированные длительности:", sorted(durations))

    try:
        _ = d2 - d1
    except ValueError as e:
        print(f"Перехвачено ValueError: {e}")
