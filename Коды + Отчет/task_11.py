"""Задание 11. Shape(ABC): базовая иерархия."""

from abc import ABC, abstractmethod
import math


class Shape(ABC):
    """Абстрактная геометрическая фигура."""

    def __init__(self, name):
        self.name = name

    @abstractmethod
    def area(self):
        """Вычисляет площадь фигуры."""

    def describe(self):
        return f"{self.name}: площадь = {self.area():.2f}"


class Circle(Shape):
    """Круг."""

    def __init__(self, radius):
        super().__init__("Круг")
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2


class Rectangle(Shape):
    """Прямоугольник."""

    def __init__(self, width, height):
        super().__init__("Прямоугольник")
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


if __name__ == "__main__":
    shapes = [Circle(3), Rectangle(4, 5)]
    for s in shapes:
        print(s.describe())

    # Ошибка возникает сразу при попытке создания экземпляра абстрактного класса,
    # а не при вызове метода.
    try:
        s = Shape("Абстрактная")
    except TypeError as e:
        print(f"Перехвачено TypeError: {e}")
