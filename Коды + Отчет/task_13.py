"""Задание 13. Абстрактное свойство."""

from abc import ABC, abstractmethod
import math


class Figure(ABC):
    """Абстрактная фигура с абстрактным свойством area."""

    def __init__(self, name):
        self.name = name

    @property
    @abstractmethod
    def area(self):
        """Абстрактное свойство площади (@property всегда сверху)."""

    def describe(self):
        return f"{self.name}: площадь = {self.area:.2f}"


class Rectangle(Figure):
    """Прямоугольник."""

    def __init__(self, width, height):
        super().__init__("Прямоугольник")
        self.width = width
        self.height = height

    @property
    def area(self):
        return self.width * self.height


class Circle(Figure):
    """Круг."""

    def __init__(self, radius):
        super().__init__("Круг")
        self.radius = radius

    @property
    def area(self):
        return math.pi * self.radius ** 2


if __name__ == "__main__":
    figs = [Rectangle(5, 6), Circle(2)]
    for f in figs:
        print(f"Чтение свойства area напрямую: {f.area:.2f} | {f.describe()}")

    try:
        _ = Figure("Тест")
    except TypeError as e:
        print(f"Перехвачено TypeError: {e}")
