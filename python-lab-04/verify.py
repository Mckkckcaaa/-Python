from collections import defaultdict
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent

def cases():
    report = defaultdict(list)

    def valid(script, values, *expected):
        report[script].append((values, "\n".join(expected) + "\n", ""))

    def invalid(script, values, error):
        report[script].append((values, "", error + "\n"))

    for values, total in (
        ("1 -2 5 -5 4 0 10 -3 2 8", 2),
        ("5 6 7 8 9 -5 -6 -7 -8 -9", 0),
        ("1 1 1 1 1 1 1 1 1 1", 10),
    ):
        valid("selected_sum", [values], f"Сумма: {total}", f"Проверка: {total}")
    invalid("selected_sum", ["1 2 3"], "Ошибка: требуется ровно 10 элементов")

    for values, low, high, count in (
        ("5 1 2 5", 1, 0, 0), ("-4 3 0 2 8", 0, 4, 2),
        ("8 2 -1 3 -5 -5", 4, 0, 2), ("7 7 7", 0, 0, 0), ("3", 0, 0, 0),
    ):
        valid("between_extrema", [values], f"Индекс первого минимума: {low}",
              f"Индекс первого максимума: {high}", f"Положительных между ними: {count}")
    invalid("between_extrema", [""], "Ошибка: список пуст")

    for values, original, filtered, ordered in (
        ("3 -1 0 3 1", [3, -1, 0, 3, 1], [3, 0, 3, 1], [3, 3, 1, 0]),
        ("-1 -5", [-1, -5], [], []), ("", [], [], []), ("0", [0], [0], [0]),
    ):
        valid("filter_sort", [values], f"Исходный список: {original}",
              f"После фильтрации: {filtered}", f"После сортировки: {ordered}")

    valid("sensor_readings", [4, "Южный вход", 10, "Лаборатория", 3, "Северный вход", 10, "Склад", 1],
          "Средняя температура: 6.00", "Южный вход: 10.00", "Северный вход: 10.00")
    valid("sensor_readings", [1, "Окно", -4], "Средняя температура: -4.00",
          "Измерений выше среднего нет")
    valid("sensor_readings", [3, "А", -2, "Б", 0, "В", 2],
          "Средняя температура: 0.00", "В: 2.00")
    valid("sensor_readings", [4, "Средний", 2, "Первый", 3, "Низкий", -8, "Последний", 5],
          "Средняя температура: 0.50", "Последний: 5.00", "Первый: 3.00", "Средний: 2.00")
    invalid("sensor_readings", [0], "Ошибка: количество должно быть положительным")

    for values, total, count in (
        ("-9 -3 -2 -1 0 1 2 3 9 10", 0, 7),
        ("3 4 5 6 7 8 10 11 12 13", 0, 0),
        ("0 0 0 0 0 0 0 0 0 0", 0, 10),
        ("-18 -9 -2 -1 0 1 2 9 18 27", 27, 10),
        ("-3 3 -2 2 36 -27 8 -8 19 -19", 9, 4),
    ):
        valid("individual_01", [values], f"Сумма: {total}", f"Количество: {count}",
              f"Проверка включением: {total}, {count}")
    invalid("individual_01", ["0 1 2"], "Ошибка: требуется ровно 10 элементов")

    for values, zeros, total, original, ordered in (
        ("3 -2 0 -2 2 0", 2, 0, [3., -2., 0., -2., 2., 0.], [0., 0., -2., -2., 2., 3.]),
        ("4 1 -3", 0, 0, [4., 1., -3.], [1., -3., 4.]),
        ("0", 1, 0, [0.], [0.]),
        ("-4 2 -2 1 -1", 0, 0, [-4., 2., -2., 1., -1.], [1., -1., 2., -2., -4.]),
        ("1.5 -2.5 0 3.25", 1, 3.25, [1.5, -2.5, 0., 3.25], [0., 1.5, -2.5, 3.25]),
        ("2 2 2", 0, 4, [2., 2., 2.], [2., 2., 2.]),
    ):
        valid("individual_02", [values], f"Количество нулей: {zeros}",
              f"Сумма после первого минимума: {total:g}",
              f"Исходный список: {original}", f"Итоговый список: {ordered}")
    invalid("individual_02", [""], "Ошибка: список пуст")

    for values, counts in (
        ("2 3 4 5 5", (1, 1, 1, 2)), ("", (0, 0, 0, 0)),
        ("2", (1, 0, 0, 0)), ("5 5 5", (0, 0, 0, 3)),
        ("4 2 4 3 2", (2, 1, 2, 0)),
    ):
        a, b, c, d = counts
        valid("individual_03", [values], f"Двоек: {a}; троек: {b}; четвёрок: {c}; пятёрок: {d}")
    for values in ("1 5", "2 6"):
        invalid("individual_03", [values], "Ошибка: оценки должны быть от 2 до 5")
    return report

def main():
    report = defaultdict(list)
    for script, examples in cases().items():
        for inputs, expected, error in examples:
            result = subprocess.run(
                [sys.executable, "-X", "utf8", f"{script}.py"], cwd=ROOT,
                input="\n".join(map(str, inputs)) + "\n",
                capture_output=True, encoding="utf-8", timeout=5,
            )
            assert result.returncode == int(bool(error)), (script, inputs, result)
            assert result.stdout == expected and result.stderr == error, (script, inputs, result)
            report[script].append({
                "input": inputs, "expected": (error or expected).rstrip("\n"),
                "output": (result.stderr or result.stdout).rstrip("\n"),
                "exit_code": result.returncode, "passed": True,
            })
    destination = ROOT / "results"
    destination.mkdir(exist_ok=True)
    (destination / "checks.json").write_text(json.dumps({
        "python": sys.version.split()[0], "cases": report,
    }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{sum(map(len, report.values()))} checks passed on Python {sys.version.split()[0]}")

if __name__ == "__main__":
    main()
