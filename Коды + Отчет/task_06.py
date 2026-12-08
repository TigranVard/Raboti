"""Задание 6. Vector2D: базовые операции."""


class Vector2D:
    """Вектор на плоскости с перегруженными базовыми операциями."""

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Vector2D(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Vector2D(self.x - other.x, self.y - other.y)

    def __eq__(self, other):
        if not isinstance(other, Vector2D):
            return NotImplemented
        return (self.x, self.y) == (other.x, other.y)

    def __abs__(self):
        return (self.x ** 2 + self.y ** 2) ** 0.5

    def __str__(self):
        return f"Vector2D({self.x}, {self.y})"


if __name__ == "__main__":
    v1 = Vector2D(1, 2)
    v2 = Vector2D(3, -1)

    print("v1 + v2 =", v1 + v2)                # оператор '+'  -> __add__
    print("v1 - v2 =", v1 - v2)                # оператор '-'  -> __sub__
    print("v1 == Vector2D(1, 2):", v1 == Vector2D(1, 2))  # оператор '==' -> __eq__
    print("abs(v2) =", abs(v2))                # функция abs() -> __abs__
    print("str(v1) =", v1)                     # print()/str() -> __str__
    print("Исходные векторы не изменились:", v1, v2)
