"""Задание 7. Vector2D: расширение операций."""

from task_06 import Vector2D as BaseVector2D


class Vector2D(BaseVector2D):
    """Расширенный вектор на плоскости с умножением на число и унарным минусом."""

    def __mul__(self, scalar):
        if not isinstance(scalar, (int, float)):
            return NotImplemented
        return Vector2D(self.x * scalar, self.y * scalar)

    def __neg__(self):
        return Vector2D(-self.x, -self.y)


if __name__ == "__main__":
    v = Vector2D(2, -5)
    print("v * 3 =", v * 3)
    print("-v =", -v)
    print("Исходный вектор v:", v)

    # Возврат NotImplemented при несовместимом типе позволяет Python сначала
    # попробовать отражённую операцию (__rmul__ у правого операнда), и если она
    # также не поддерживается, интерпретатор сам поднимает стандартное TypeError.
    # Операции возвращают новые объекты, чтобы не нарушать неизменность операндов.
    try:
        res = v * "текст"
    except TypeError as e:
        print(f"Перехвачено TypeError: {e}")
