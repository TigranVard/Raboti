"""Задание 19*. Полиморфная система платежей с фабрикой."""

from abc import ABC, abstractmethod


class Payment(ABC):
    """Абстрактный платёж."""

    def __init__(self, account):
        self.account = account
        self.spent = 0.0

    @abstractmethod
    def pay(self, amount):
        """Оплата заказа."""

    @abstractmethod
    def refund(self, amount):
        """Возврат средств."""

    def info(self):
        return f"{self.__class__.__name__} [{self.account}]: итого списано {self.spent:.2f} руб."


class CardPayment(Payment):
    """Оплата картой с проверкой баланса."""

    def __init__(self, account, balance):
        super().__init__(account)
        self.balance = balance

    def pay(self, amount):
        if amount > self.balance:
            raise ValueError(f"Недостаточно средств на карте ({self.balance} < {amount})")
        self.balance -= amount
        self.spent += amount

    def refund(self, amount):
        self.balance += amount
        self.spent -= amount


class CryptoPayment(Payment):
    """Оплата криптовалютой."""

    def __init__(self, account, rate):
        super().__init__(account)
        self.rate = rate

    def pay(self, amount):
        self.spent += amount

    def refund(self, amount):
        self.spent -= amount


class CashPayment(Payment):
    """Оплата наличными."""

    def __init__(self, account):
        super().__init__(account)

    def pay(self, amount):
        self.spent += amount

    def refund(self, amount):
        self.spent -= amount


if __name__ == "__main__":
    # Классы в Python являются объектами первого класса, поэтому их можно хранить в словаре
    factory = {
        "card": CardPayment,
        "crypto": CryptoPayment,
        "cash": CashPayment,
    }

    specs = [
        ("card", "Иванов И.И.", 5000),
        ("crypto", "0x9F12...A4", 95.0),
        ("cash", "Касса №1"),
    ]

    # Создание объектов без условных конструкций if
    payments = [factory[spec[0]](*spec[1:]) for spec in specs]

    for p in payments:
        p.pay(1200)

    payments[0].refund(200)

    for p in payments:
        print(p.info())

    try:
        payments[0].pay(10000)
    except ValueError as e:
        print(f"Перехвачено ValueError: {e}")
