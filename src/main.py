from metrics.average_check import calculate_aov
from metrics.conversion_rate import calculate_conversion
from metrics.roi import calculate_roi


def read_number(prompt: str, number_type):
    """Считывает число с понятным сообщением при неверном вводе."""
    value = input(prompt)
    try:
        return number_type(value)
    except ValueError:
        if number_type is int:
            raise ValueError("Введите целое число") from None
        raise ValueError("Введите число") from None


def main() -> None:
    """Запускает консольный калькулятор бизнес-метрик."""
    print("Business Metrics Calculator 🧌")
    print("1 — ROI, 2 — конверсия, 3 — средний чек")
    try:
        choice = input("Выберите метрику: ")
        if choice == "1":
            revenue = read_number("Выручка: ", float)
            costs = read_number("Затраты: ", float)
            print(f"ROI: {calculate_roi(revenue, costs):.2f}%")
        elif choice == "2":
            conversions = read_number("Конверсии: ", int)
            visitors = read_number("Посетители: ", int)
            result = calculate_conversion(conversions, visitors)
            print(f"Конверсия: {result:.2f}%")
        elif choice == "3":
            revenue = read_number("Выручка: ", float)
            orders = read_number("Заказы: ", int)
            print(f"Средний чек: {calculate_aov(revenue, orders):.2f}")
        else:
            print("Неизвестная метрика")
    except (ValueError, TypeError) as error:
        print(f"Ошибка: {error}")


if __name__ == "__main__":
    main()
