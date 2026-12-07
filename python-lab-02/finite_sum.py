from math import log

if __name__ == "__main__":
    n = int(input())
    x = float(input())
    if not (0 <= n <= 10_000 and 0 < x <= 100):
        raise SystemExit("Ошибка: недопустимые n или x")
    total = 0.0
    for k in range(1, n + 1):
        total += log(k * x) / k**2
    print(f"S = {total:.10f}")
