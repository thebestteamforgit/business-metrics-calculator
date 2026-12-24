from metrics.average_check import calculate_aov
from metrics.conversion_rate import calculate_conversion
from metrics.roi import calculate_roi


def main() -> None:
    """Запускает консольный калькулятор бизнес-метрик."""
    print("Business Metrics Calculator 🧌")
    print("1 — ROI, 2 — конверсия, 3 — средний чек")
    try:
        choice = input("Выберите метрику: ")
        if choice == "1":
            revenue = float(input("Выручка: "))
            costs = float(input("Затраты: "))
            print(f"ROI: {calculate_roi(revenue, costs):.2f}%")
        elif choice == "2":
            conversions = int(input("Конверсии: "))
            visitors = int(input("Посетители: "))
            result = calculate_conversion(conversions, visitors)
            print(f"Конверсия: {result:.2f}%")
        elif choice == "3":
            revenue = float(input("Выручка: "))
            orders = int(input("Заказы: "))
            print(f"Средний чек: {calculate_aov(revenue, orders):.2f}")
        else:
            print("Неизвестная метрика")
    except (ValueError, TypeError) as error:
        print(f"Ошибка: {error}")


if __name__ == "__main__":
    main()
