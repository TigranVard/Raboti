"""Задание 16. Ведомость фигур."""

from task_12 import Circle, Rectangle, Triangle


if __name__ == "__main__":
    shapes = [
        Circle(3),
        Rectangle(2, 5),
        Triangle(3, 4, 5),
        Circle(1.5),
        Rectangle(4, 4),
    ]

    print("Ведомость фигур:")
    for s in shapes:
        print(" -", s.describe())

    # Обработка без проверок типов благодаря единому контракту Shape
    sorted_shapes = sorted(shapes, key=lambda s: s.area())
    print("\nОтсортировано по возрастанию площади:")
    for s in sorted_shapes:
        print(" -", s.describe())

    total_area = sum(s.area() for s in shapes)
    largest = max(shapes, key=lambda s: s.area())

    print(f"\nСуммарная площадь: {total_area:.2f}")
    print(f"Самая большая фигура: {largest.describe()}")
