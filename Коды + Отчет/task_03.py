"""Задание 3. Полиморфная функция."""

from task_01 import Cat, Robot, Human


class Car:
    """Класс автомобиля."""

    def speak(self):
        return "Вр-р-р двигателя"


def speak_all(participants):
    """Вызывает метод speak() у каждого участника без проверки типов."""
    for p in participants:
        print(p.speak())


if __name__ == "__main__":
    group = [Cat(), Robot(), Human(), Car()]
    # Код функции speak_all остался неизменным при добавлении нового класса Car,
    # так как единственным достаточным условием (контрактом) является наличие метода speak().
    speak_all(group)
