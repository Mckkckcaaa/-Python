from collections import defaultdict
import json
import math
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent

def cases():
    cases = defaultdict(list)

    def valid(script, values, *expected):
        cases[script].append((values, expected, ""))

    def invalid(script, values, expected):
        cases[script].append((values, (), expected))

    for x in (-100, -1, 0, 0.001, 4.999, 5, 6, 100):
        expected = 2*x*x + math.cos(x) if x <= 0 else (
            x + 1 if x < 5 else math.sin(2*x) - x*x
        )
        valid("branch", [x], f"y = {expected:.6f}")
    for x in (-101, 101):
        invalid("branch", [x], "Ошибка: x вне [-100, 100]")

    seasons = ("Зима", "Зима", "Весна", "Весна", "Весна", "Лето",
               "Лето", "Лето", "Осень", "Осень", "Осень", "Зима")
    for mode in ("season_if", "season_match"):
        for month, season in enumerate(seasons, 1):
            valid(mode, [month], season)
        for month in (0, 13):
            valid(mode, [month], "Ошибка: номер месяца")

    for n, x in ((0, 1), (1, 1), (3, 0.5), (10_000, 100), (1, 0.001)):
        expected = math.fsum((math.log(k) + math.log(x)) / (k*k) for k in range(1, n+1))
        valid("finite_sum", [n, x], f"S = {expected:.10f}")
    for inputs in ((-1, 1), (10001, 1), (2, 0), (2, 101)):
        invalid("finite_sum", inputs, "Ошибка: недопустимые n или x")

    for values, expected in (([0], 0), ([-3, -2, 0], 0),
                             ([3, -2, 5, 0], 8), ([7, 0, 50], 7)):
        valid("positive_sum", values, f"Сумма: {expected}")

    for a in (0, 0.25, 1, 2, 1_000_000):
        valid("sqrt_iteration", [a], f"Корень: {math.sqrt(a):.12f}")
    for a in (-1, 1_000_001):
        invalid("sqrt_iteration", [a], "Ошибка: a вне [0, 1000000]")

    for x in (0.1, 0.55, 1):
        exact = 0.5772156649015329 + math.log(x) + math.fsum(
            x**k / (k * math.factorial(k)) for k in range(1, 51)
        )
        valid("exponential_integral", [x], f"Ei = {exact:.10f}")
    for x in (0.09, 1.01):
        invalid("exponential_integral", [x], "Ошибка: x вне [0.1, 1]")

    for mass, pay in [(0, "0.00"), (50, "15.00"), (50.01, "25.00"),
                      (75, "37.50"), (75.01, "48.76"), (90, "58.50"),
                      (90.01, "83.01"), (100, "90.00"), (1000, "720.00")]:
        valid("individual_01", [mass], f"Оплата: {pay} руб.")
    for mass in (-0.01, 1000.01):
        invalid("individual_01", [mass], "Ошибка: масса вне [0, 1000]")

    for x, y, result in [(1, 1, True), (12, 4, True), (11, 3, False), (3, 12, False)]:
        valid("individual_02", [x, y], "Делится" if result else "Не делится")
    for inputs in ((0, 1), (9, 0)):
        invalid("individual_02", inputs, "Ошибка: нужны натуральные числа")

    for n, answer in ((1, [1]), (6, [1, 2, 3, 6]), (13, [1, 13]), (36, [1, 2, 3, 4, 6, 9, 12, 18, 36]),
                      (100_000, sorted(2**i * 5**j for i in range(6) for j in range(6)))):
        valid("individual_03", [n], "Делители: " + " ".join(map(str, answer)))
    for n in (0, 100_001):
        invalid("individual_03", [n], "Ошибка: n вне [1, 100000]")

    for x in (-1, 0, 0.5, 1):
        valid("individual_04", [x], f"sinh = {math.sinh(x):.10f}")
    for x in (-1.01, 1.01):
        invalid("individual_04", [x], "Ошибка: x вне [-1, 1]")
    return cases

def check_summary(script, printed, expected):
    if script == "exponential_integral":
        assert abs(float(printed[0].split("=")[1]) - float(expected[0].split("=")[1])) <= 2e-10
        assert float(printed[2].split(":")[1]) <= 1e-10
        assert 1 <= int(printed[1].split(":")[1]) <= 1000
    else:
        assert printed[:len(expected)] == list(expected), (printed, expected)
    if script == "sqrt_iteration":
        assert float(printed[2].split(":")[1]) <= 1e-10
        assert 0 <= int(printed[1].split(":")[1]) <= 1000
    if script == "individual_04":
        assert 1 <= int(printed[1].split(":")[1]) <= 1000
        assert all(float(printed[i].split(":")[1]) <= 2e-10 for i in (2, 4, 5))

def main():
    report = defaultdict(list)
    for script, script_cases in cases().items():
        for inputs, expected, error in script_cases:
            result = subprocess.run(
                [sys.executable, "-X", "utf8", f"{script}.py"], cwd=ROOT,
                input="\n".join(map(str, inputs)) + "\n",
                capture_output=True, encoding="utf-8", timeout=5,
            )
            assert result.returncode == int(bool(error)), (script, inputs, result)
            assert result.stderr.strip() == error, (script, inputs, result.stderr)
            if error:
                assert not result.stdout
            else:
                check_summary(script, result.stdout.splitlines(), expected)
            report[script].append({
                "input": inputs, "expected": error or "\n".join(expected),
                "output": result.stdout.strip() or result.stderr.strip(),
                "exit_code": result.returncode, "passed": True,
            })
    assert [r["output"] for r in report["season_if"]] == [
        r["output"] for r in report["season_match"]
    ]
    destination = ROOT / "results"
    destination.mkdir(exist_ok=True)
    (destination / "checks.json").write_text(
        json.dumps({"python": sys.version.split()[0], "cases": report}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    count = sum(map(len, report.values()))
    print(f"{count} checks passed on Python {sys.version.split()[0]}")

if __name__ == "__main__":
    main()

