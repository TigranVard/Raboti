"""Задание 20*. Отделы сотрудников."""

from abc import ABC, abstractmethod


class Employee(ABC):
    """Абстрактный сотрудник."""

    def __init__(self, name):
        self.name = name

    @abstractmethod
    def income(self):
        """Расчёт дохода сотрудника."""

    @abstractmethod
    def describe(self):
        """Описание сотрудника."""


class Manager(Employee):
    """Менеджер (оклад + бонус)."""

    def __init__(self, name, salary, bonus):
        super().__init__(name)
        self.salary = salary
        self.bonus = bonus

    def income(self):
        return self.salary + self.bonus

    def describe(self):
        return f"Менеджер {self.name}: доход {self.income()} руб."


class Developer(Employee):
    """Разработчик (почасовая ставка * часы)."""

    def __init__(self, name, rate, hours):
        super().__init__(name)
        self.rate = rate
        self.hours = hours

    def income(self):
        return self.rate * self.hours

    def describe(self):
        return f"Разработчик {self.name}: доход {self.income()} руб."


class Intern(Employee):
    """Стажёр (фиксированная стипендия)."""

    def __init__(self, name, stipend):
        super().__init__(name)
        self.stipend = stipend

    def income(self):
        return self.stipend

    def describe(self):
        return f"Стажёр {self.name}: доход {self.income()} руб."


class Department:
    """Отдел сотрудников с перегрузкой +, len() и str()."""

    def __init__(self, name):
        self.name = name
        self.staff = []

    def add(self, employee):
        self.staff.append(employee)

    def __add__(self, other):
        if not isinstance(other, Department):
            return NotImplemented
        merged = Department(f"{self.name} + {other.name}")
        merged.staff = self.staff + other.staff
        return merged

    def __len__(self):
        return len(self.staff)

    def __str__(self):
        return f"Отдел '{self.name}' (сотрудников: {len(self)})"


if __name__ == "__main__":
    dep1 = Department("Разработка")
    dep1.add(Manager("Анна", 80000, 20000))
    dep1.add(Developer("Иван", 1200, 160))
    dep1.add(Intern("Олег", 25000))

    dep2 = Department("Аналитика")
    dep2.add(Manager("Мария", 75000, 15000))
    dep2.add(Developer("Пётр", 1100, 150))
    dep2.add(Intern("Елена", 22000))

    united = dep1 + dep2
    print(united)
    print("Количество сотрудников:", len(united))

    print("\nВедомость сотрудников:")
    for emp in united.staff:
        print(" -", emp.describe())

    total_payroll = sum(e.income() for e in united.staff)
    print(f"\nСуммарный фонд оплаты труда: {total_payroll} руб.")

    try:
        _ = Employee("Тест")
    except TypeError as e:
        print(f"Перехвачено TypeError: {e}")
