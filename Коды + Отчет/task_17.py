"""Задание 17. Кошелёк с суммами."""

from task_08 import Money


if __name__ == "__main__":
    wallet = [
        Money(500, "руб."),
        Money(20, "USD"),
        Money(150, "руб."),
        Money(50, "USD"),
        Money(1200, "руб."),
        Money(10, "USD"),
    ]

    rub_amounts = [m for m in wallet if m.currency == "руб."]
    usd_amounts = [m for m in wallet if m.currency == "USD"]

    total_rub = Money(0, "руб.")
    for m in rub_amounts:
        total_rub = total_rub + m

    print("Суммы в рублях:", rub_amounts)
    print("Итого в рублях:", total_rub)
    print("Отсортированные рубли:", sorted(rub_amounts))
    print("Отсортированные доллары:", sorted(usd_amounts))

    # Метод list.index() перебирает элементы и сравнивает их через оператор == (__eq__)
    target = Money(1200, "руб.")
    pos = wallet.index(target)
    print(f"Позиция {target} в общем списке: индекс {pos}")
