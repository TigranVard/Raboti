"""Задание 8. Money: сравнение, хеширование, сложение."""


class Money:
    """Денежная сумма с проверкой валюты и согласованным хешированием."""

    def __init__(self, amount, currency="руб."):
        if amount < 0:
            raise ValueError("Сумма не может быть отрицательной")
        self.amount = round(float(amount), 2)
        self.currency = currency

    def __eq__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        return (self.amount, self.currency) == (other.amount, other.currency)

    def __hash__(self):
        # __hash__ согласован с __eq__: равные суммы в одной валюте дают одинаковый хеш
        return hash((self.amount, self.currency))

    def __lt__(self, other):
        if self.currency != other.currency:
            raise ValueError("Сравнивать можно только одинаковые валюты")
        return self.amount < other.amount

    def __add__(self, other):
        if self.currency != other.currency:
            raise ValueError("Складывать можно только одинаковые валюты")
        return Money(self.amount + other.amount, self.currency)

    def __str__(self):
        return f"{self.amount:.2f} {self.currency}"

    def __repr__(self):
        return f"Money({self.amount:.2f}, {self.currency!r})"


if __name__ == "__main__":
    amounts = [Money(300), Money(50), Money(150), Money(100)]

    sorted_amounts = sorted(amounts)
    print("Отсортированный список:", sorted_amounts)

    total = Money(0)
    for m in amounts:
        total = total + m
    print("Итоговая сумма:", total)

    wallet_dict = {Money(100): "Стипендия", Money(300): "Премия"}
    print("Поиск в словаре по ключу Money(100):", wallet_dict[Money(100)])

    try:
        _ = Money(100, "руб.") < Money(10, "USD")
    except ValueError as e:
        print(f"Перехвачено ValueError: {e}")
