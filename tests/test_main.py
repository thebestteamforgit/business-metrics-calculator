from pathlib import Path
import subprocess
import sys

import pytest


ENTRY_POINT = Path(__file__).resolve().parents[1] / "src" / "main.py"


def run_calculator(user_input):
    result = subprocess.run(
        [sys.executable, "-X", "utf8", str(ENTRY_POINT)],
        input=user_input,
        encoding="utf-8",
        capture_output=True,
        check=True,
        timeout=5,
    )
    assert result.stderr == ""
    return result.stdout


@pytest.mark.parametrize(
    "user_input, expected",
    [
        ("1\n1500\n1000\n", "ROI: 50.00%"),
        ("2\n25\n500\n", "Конверсия: 5.00%"),
        ("3\n12000\n40\n", "Средний чек: 300.00"),
    ],
)
def test_main_calculates_selected_metric(user_input, expected):
    output = run_calculator(user_input)
    assert output.endswith(expected + "\n")


@pytest.mark.parametrize(
    "user_input, expected",
    [
        ("1\nabc\n", "Ошибка: Введите число"),
        ("1\n1500\nabc\n", "Ошибка: Введите число"),
        ("2\n1.5\n", "Ошибка: Введите целое число"),
        ("2\n25\nabc\n", "Ошибка: Введите целое число"),
        ("3\nabc\n", "Ошибка: Введите число"),
        ("3\n12000\nabc\n", "Ошибка: Введите целое число"),
        ("1\n\n", "Ошибка: Введите число"),
        ("2\n\n", "Ошибка: Введите целое число"),
        ("1\n1500\n0\n", "Ошибка: Затраты не могут быть нулевыми"),
        ("2\n25\n0\n", "Ошибка: Посетители не могут быть нулевыми"),
        ("3\n12000\n0\n", "Ошибка: Число заказов не может быть нулевым"),
    ],
)
def test_main_handles_invalid_input(user_input, expected):
    output = run_calculator(user_input)
    assert output.endswith(expected + "\n")


def test_main_handles_unknown_metric():
    output = run_calculator("99\n")
    assert output.endswith("Неизвестная метрика\n")
