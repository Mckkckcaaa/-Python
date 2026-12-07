from math import log

if __name__ == "__main__":
    x = float(input())
    if not 0.1 <= x <= 1:
        raise SystemExit("Ошибка: x вне [0.1, 1]")
    k = 1
    term = x
    total = term
    while abs(term) / 3 > 1e-10:
        if k == 1000:
            raise SystemExit("Ошибка: предел членов")
        term *= x * k / (k + 1)**2
        k += 1
        total += term
    result = 0.5772156649015329 + log(x) + total
    print(f"Ei = {result:.10f}")
    print(f"Членов: {k}")
    print(f"Оценка остатка: {abs(term) / 3:.3e}")
