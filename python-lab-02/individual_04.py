from math import factorial, fsum, sinh

if __name__ == "__main__":
    x = float(input())
    if not -1 <= x <= 1:
        raise SystemExit("Ошибка: x вне [-1, 1]")
    k = 0
    term = x
    total = term
    while abs(term) > 1e-10:
        if k + 1 == 1000:
            raise SystemExit("Ошибка: предел членов")
        term *= x * x / ((2 * k + 2) * (2 * k + 3))
        k += 1
        total += term

    reference_terms = []
    for index in range(50):
        power = 2 * index + 1
        reference_terms.append(x**power / factorial(power))
    reference = fsum(reference_terms)
    print(f"sinh = {total:.10f}")
    print(f"Членов: {k + 1}")
    print(f"Оценка остатка: {abs(term):.3e}")
    print(f"Проверка 50 членов: {reference:.12f}")
    print(f"Расхождение: {abs(total - reference):.3e}")
    print(f"Расхождение с math.sinh: {abs(total - sinh(x)):.3e}")
