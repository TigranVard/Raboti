"""Задание 14. Payment: интерфейс как контракт."""

from abc import ABC, abstractmethod


class Payment(ABC):
    """Абстрактный платёжный инструмент."""

    def __init__(self, account):
        self.account = account
        self.total_paid = 0.0

    @abstractmethod
    def pay(self, amount):
        """Провести оплату."""

    @abstractmethod
    def refund(self, amount):
        """Выполнить возврат."""

    def info(self):
        return f"{self.__class__.__name__} ({self.account}): оплачено {self.total_paid:.2f} руб."


class CardPayment(Payment):
    """Оплата банковской картой с проверкой баланса."""

    def __init__(self, account, balance):
        super().__init__(account)
        self.balance = balance

    def pay(self, amount):
        if amount > self.balance:
            raise ValueError("Недостаточно средств на карте")
        self.balance -= amount
        self.total_paid += amount

    def refund(self, amount):
        self.balance += amount
        self.total_paid -= amount


class CryptoPayment(Payment):
    """Оплата криптовалютой с конвертацией по курсу."""

    def __init__(self, account, rate):
        super().__init__(account)
        self.rate = rate

    def pay(self, amount):
        crypto_amount = amount / self.rate
        self.total_paid += amount
        print(f"Списано {crypto_amount:.4f} у.е. по курсу {self.rate}")

    def refund(self, amount):
        self.total_paid -= amount


def process(payments, amount):
    """Полиморфно проводит оплату по всем платёжным средствам."""
    for p in payments:
        p.pay(amount)
        print(p.info())


if __name__ == "__main__":
    p1 = CardPayment("4276 **** 1234", 5000)
    p2 = CryptoPayment("0xABC...789", 90.0)

    print("isinstance(p1, Payment):", isinstance(p1, Payment))
    process([p1, p2], 1800)

    # Интерфейс задаёт строгий контракт операций, обязательный для всех наследников
    try:
        _ = Payment("account")
    except TypeError as e:
        print(f"Перехвачено TypeError: {e}")
