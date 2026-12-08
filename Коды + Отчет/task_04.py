"""Задание 4. Строковые представления: __str__ и __repr__."""


class Book:
    """Класс книги с пользовательским и отладочным представлением."""

    def __init__(self, title, author):
        self.title = title
        self.author = author

    def __str__(self):
        return f"{self.title} — {self.author}"

    def __repr__(self):
        return f"Book({self.title!r})"


if __name__ == "__main__":
    books = [
        Book("Мастер и Маргарита", "М. А. Булгаков"),
        Book("Преступление и наказание", "Ф. М. Достоевский"),
        Book("Евгений Онегин", "А. С. Пушкин"),
    ]

    print("Построчный вывод (используется __str__):")
    for b in books:
        print(b)

    print("\nВывод списка целиком (используется __repr__):")
    # При печати контейнеров (списков, словарей) Python вызывает __repr__ элементов.
    # Без переопределения __repr__ выводились бы стандартные адреса объектов в памяти.
    print(books)
