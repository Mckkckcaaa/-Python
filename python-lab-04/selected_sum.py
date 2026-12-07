if __name__ == "__main__":
    values = list(map(int, input().split()))
    if len(values) != 10:
        raise SystemExit("Ошибка: требуется ровно 10 элементов")

    total = 0
    for value in values:
        if abs(value) < 5:
            total += value

    print(f"Сумма: {total}")
    print(f"Проверка: {sum(value for value in values if abs(value) < 5)}")
