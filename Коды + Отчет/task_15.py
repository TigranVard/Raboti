"""Задание 15. Контракт без abc: NotImplementedError."""


class Storage:
    """Базовый класс хранилища с контрактом через NotImplementedError."""

    def save(self, data):
        raise NotImplementedError("Реализуйте save в наследнике")


class MemoryStorage(Storage):
    """Хранилище в оперативной памяти."""

    def __init__(self):
        self.items = []

    def save(self, data):
        self.items.append(data)


class FileStorage(Storage):
    """Имитация файлового хранилища."""

    def __init__(self, filename):
        self.filename = filename

    def save(self, data):
        print(f"Запись '{data}' в файл {self.filename}")


if __name__ == "__main__":
    mem = MemoryStorage()
    mem.save("Запись 1")
    print("MemoryStorage:", mem.items)

    file_st = FileStorage("log.txt")
    file_st.save("Запись 2")

    # В отличие от ABC (ошибка при создании экземпляра), NotImplementedError
    # позволяет создать объект базового или неполного класса, а ошибка
    # возникнет только при фактическом вызове нереализованного метода.
    raw = Storage()
    try:
        raw.save("Тест")
    except NotImplementedError as e:
        print(f"Перехвачено NotImplementedError: {e}")
