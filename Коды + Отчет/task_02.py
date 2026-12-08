"""Задание 2. Полиморфизм подтипов."""


class Bird:
    """Базовый класс птицы."""

    def __init__(self, name):
        self.name = name

    def move(self):
        return "Перемещается"


class Sparrow(Bird):
    """Класс воробья."""

    def move(self):
        return "Летит"


class Penguin(Bird):
    """Класс пингвина."""

    def move(self):
        return "Плавает"


if __name__ == "__main__":
    birds = [Bird("Птица"), Sparrow("Воробей"), Penguin("Пингвин")]

    for bird in birds:
        print(f"{bird.name}: {bird.move()}")

    print("Sparrow является Bird:", isinstance(birds[1], Bird))
    print("Penguin является Bird:", isinstance(birds[2], Bird))

    # Отличие от утиной типизации: полиморфизм подтипов опирается на общую иерархию
    # наследования (базовый класс Bird задаёт контракт), тогда как при утиной типизации
    # классы не связаны общим предком и объединяются только одинаковыми именами методов.
