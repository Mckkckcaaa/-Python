if __name__ == "__main__":
    n = int(input())
    if not 1 <= n <= 100_000:
        raise SystemExit("Ошибка: n вне [1, 100000]")
    divisors = []
    for candidate in range(1, n + 1):
        if n % candidate == 0:
            divisors.append(candidate)
    print("Делители:", *divisors)
