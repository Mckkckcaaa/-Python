if __name__ == "__main__":
    values = list(map(int, input().split()))
    if len(values) != 10:
        raise SystemExit("Ошибка: требуется ровно 10 элементов")

    total = 0
    count = 0
    for value in values:
        if abs(value) < 3 or value % 9 == 0:
            total += value
            count += 1

    selected = [value for value in values if abs(value) < 3 or value % 9 == 0]
    print(f"Сумма: {total}")
    print(f"Количество: {count}")
    print(f"Проверка включением: {sum(selected)}, {len(selected)}")
