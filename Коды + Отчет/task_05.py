"""Задание 5. Полиморфные агрегаты."""


class Item:
    """Товарная позиция."""

    def __init__(self, name, price):
        self.name = name
        self.price = price

    def total(self):
        return self.price

    def __repr__(self):
        return f"Item({self.name!r}, {self.total()})"


class Service:
    """Услуга с почасовой оплатой."""

    def __init__(self, name, hourly_rate, hours):
        self.name = name
        self.hourly_rate = hourly_rate
        self.hours = hours

    def total(self):
        return self.hourly_rate * self.hours

    def __repr__(self):
        return f"Service({self.name!r}, {self.total()})"


if __name__ == "__main__":
    order = [
        Item("Клавиатура", 2500),
        Item("Мышь", 800),
        Service("Настройка ПО", 600, 3),
        Service("Консультация", 450, 2),
        Item("Коврик", 500),
    ]

    # Единый контракт total() позволяет агрегировать объекты разных классов без isinstance
    total_sum = sum(pos.total() for pos in order)
    most_expensive = max(order, key=lambda p: p.total())
    expensive_items = [pos for pos in order if pos.total() > 1000]

    print("Суммарная стоимость:", total_sum)
    print("Самая дорогая позиция:", most_expensive)
    print("Позиции дороже 1000:", expensive_items)
