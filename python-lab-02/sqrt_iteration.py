import math

if __name__ == "__main__":
    a = float(input())
    if not 0 <= a <= 1_000_000:
        raise SystemExit("Ошибка: a вне [0, 1000000]")
    iterations = 0
    estimate = 0.0
    if a > 0:
        estimate = max(1.0, a)
        for iterations in range(1, 1001):
            next_estimate = (estimate + a / estimate) / 2
            change = abs(next_estimate - estimate)
            estimate = next_estimate
            if change <= 1e-10:
                break
        else:
            raise SystemExit("Ошибка: предел итераций")
    print(f"Корень: {estimate:.12f}")
    print(f"Итераций: {iterations}")
    print(f"Расхождение: {abs(estimate - math.sqrt(a)):.3e}")
