from collections import defaultdict
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parent

CASES = {
    "replace_spaces": [
        (["мама мыла раму"], "Предложение после замены: мама_мыла_раму", ""),
        ([" а  б "], "Предложение после замены: _а__б_", ""),
        ([""], "Предложение после замены: ", ""),
        (["а\tб"], "Предложение после замены: а\tб", ""),
        (["a\u00a0b c"], "Предложение после замены: a\u00a0b_c", ""),
    ],
    "remove_middle": [
        (["кот"], "Результат: кт", ""),
        (["полк"], "Результат: пк", ""),
        (["я"], "Результат: ", ""),
        (["ab"], "Результат: ", ""),
        ([""], "", "Ошибка: слово не должно быть пустым"),
    ],
    "justify_text": [
        (["мама мыла раму", 17], "мама   мыла  раму", ""),
        (["а б    в", 8], "а   б  в", ""),
        (["а б", 3], "а б", ""),
        (["а б в г", 10], "а  б  в  г", ""),
        (["а б", 10000], "а" + " " * 9998 + "б", ""),
        (["а б", 10001], "", "Ошибка: недопустимая длина"),
        (["а б", 2], "", "Ошибка: недопустимая длина"),
        (["", 3], "", "Ошибка: нужно не менее двух слов"),
        (["слово", 5], "", "Ошибка: нужно не менее двух слов"),
        ([" а б", 5], "", "Ошибка: допустимы только пробелы между словами"),
        (["а б ", 5], "", "Ошибка: допустимы только пробелы между словами"),
        (["а\tб", 5], "", "Ошибка: допустимы только пробелы между словами"),
    ],
    "individual_01": [
        ([""], "", ""),
        (["и"], "", ""),
        (["аааа"], "", ""),
        (["ииии"], "и\nи", ""),
        (["аИбiви"], "и", ""),
        ([" и!и"], "и\nи", ""),
        (["а" * 999 + "и"], "и", ""),
    ],
    "individual_02": [
        (["нк"], "Раньше н", ""),
        (["кн"], "Раньше к", ""),
        (["КНнк"], "Раньше н", ""),
        (["Нkкн"], "Раньше к", ""),
        (["а" * 998 + "нк"], "Раньше н", ""),
        (["кукурузный"], "Раньше к", ""),
    ],
    "individual_03": [
        (["я"], "я", ""),
        (["ab"], "ba", ""),
        (["Привет"], "риветП", ""),
        (["aaaa"], "aaaa", ""),
        (["А" + "я" * 999], "я" * 999 + "А", ""),
    ],
}

def main():
    report = defaultdict(list)
    for script, examples in CASES.items():
        for inputs, expected, error in examples:
            result = subprocess.run(
                [sys.executable, "-X", "utf8", f"{script}.py"], cwd=ROOT,
                input="\n".join(map(str, inputs)) + "\n", text=True,
                encoding="utf-8", capture_output=True, timeout=5,
            )
            expected_stdout = expected + "\n" if expected else ""
            assert result.returncode == int(bool(error)), (script, inputs, result)
            assert result.stdout == expected_stdout, (script, inputs, result.stdout)
            assert result.stderr == (error + "\n" if error else ""), (script, inputs, result.stderr)
            if script == "justify_text" and not error:
                text, target = inputs
                words = result.stdout[:-1].split()
                gaps = [len(gap) for gap in re.findall(" +", result.stdout[:-1])]
                assert len(result.stdout[:-1]) == target and words == text.split()
                assert max(gaps) - min(gaps) <= 1 and gaps == sorted(gaps, reverse=True)
            report[script].append({
                "input": inputs, "expected_stdout": expected_stdout, "expected_stderr": error,
                "stdout": result.stdout, "stderr": result.stderr,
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
