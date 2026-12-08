"""Задание 1. Утиная типизация."""


class Cat:
    """Класс кошки."""

    def speak(self):
        return "Мяу"


class Robot:
    """Класс робота."""

    def speak(self):
        return "Бип-буп"


class Human:
    """Класс человека."""

    def speak(self):
        return "Привет!"


if __name__ == "__main__":
    participants = [Cat(), Robot(), Human(), "просто строка"]

    # Утиная типизация (duck typing) проверяет поведение объекта (наличие метода speak),
    # а не его тип или принадлежность к иерархии наследования.
    # Отсутствие метода обнаруживается только в момент его вызова (во время выполнения).
    for item in participants:
        try:
            print(item.speak())
        except AttributeError as e:
            print(f"Перехвачено AttributeError для {item!r}: {e}")
