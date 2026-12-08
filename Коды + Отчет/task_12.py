"""Задание 12. Triangle и незавершённый наследник."""

from abc import ABC, abstractmethod
import math


class Shape(ABC):
    """Абстрактная геометрическая фигура с площадью и периметром."""

    def __init__(self, name):
        self.name = name

    @abstractmethod
    def area(self):
        """Площадь."""

    @abstractmethod
    def perimeter(self):
        """Периметр."""

    def describe(self):
        return f"{self.name}: площадь = {self.area():.2f}, периметр = {self.perimeter():.2f}"


class Circle(Shape):
    """Круг."""

    def __init__(self, radius):
        super().__init__("Круг")
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

    def perimeter(self):
        return 2 * math.pi * self.radius


class Rectangle(Shape):
    """Прямоугольник."""

    def __init__(self, width, height):
        super().__init__("Прямоугольник")
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)


class Triangle(Shape):
    """Треугольник по трём сторонам (формула Герона)."""

    def __init__(self, a, b, c):
        super().__init__("Треугольник")
        self.a = a
        self.b = b
        self.c = c

    def perimeter(self):
        return self.a + self.b + self.c

    def area(self):
        s = self.perimeter() / 2
        return math.sqrt(s * (s - self.a) * (s - self.b) * (s - self.c))


class BrokenShape(Shape):
    """Незавершённый наследник (не реализован метод perimeter)."""

    def __init__(self):
        super().__init__("Сломанная фигура")

    def area(self):
        return 0


if __name__ == "__main__":
    shapes = [Circle(2), Rectangle(3, 4), Triangle(3, 4, 5)]
    for s in shapes:
        print(s.describe())

    # ABC защищает программу от неполных реализаций на этапе инстанцирования
    try:
        broken = BrokenShape()
    except TypeError as e:
        print(f"Перехвачено TypeError: {e}")
