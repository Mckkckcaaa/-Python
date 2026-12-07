# Лабораторная работа № 1

Основы Python и работа в VS Code и Zed. Выбраны вариант 1 для первого индивидуального задания и вариант 13 для второго.

## Запуск в Windows

Откройте папку `python-lab-01` в редакторе. Для запуска используйте Python 3.14 и стандартную библиотеку.

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe --version
.\.venv\Scripts\python.exe individual_01.py
.\.venv\Scripts\python.exe individual_02.py
```

Вводите каждое значение на отдельной строке. Дробная часть отделяется точкой. В VS Code выберите `.venv` через команду `Python: Select Interpreter`, в Zed — через `toolchain: select`. Путь можно проверить командой `python -c "import sys; print(sys.executable)"`.

| Программа | Входные данные |
| --- | --- |
| [hello.py](hello.py) | Без ввода |
| [zed_example.py](zed_example.py) | Количество и цена |
| [user.py](user.py) | Имя, возраст и город |
| [arithmetic.py](arithmetic.py) | Ответ на пример |
| [numbers.py](numbers.py) | Четыре вещественных числа; сумма последних двух ненулевая |
| [individual_01.py](individual_01.py) | Два вещественных числа |
| [individual_02.py](individual_02.py) | Положительное шестизначное число |

## Результаты

- [Общие и демонстрационные программы](results/basic.txt)
- [Индивидуальные задания](results/individual.txt)
- [Отчёт](doc/report.pdf)

[Условия лабораторной работы](https://drive.google.com/file/d/1B4sIgOhjPKo6W5bZo6D2RgjBrR1z_q-C/view)
