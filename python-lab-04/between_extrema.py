if __name__ == "__main__":
    values = list(map(int, input().split()))
    if not values:
        raise SystemExit("Ошибка: список пуст")

    min_index = max_index = 0
    for index, item in enumerate(values):
        if item < values[min_index]:
            min_index = index
        if item > values[max_index]:
            max_index = index

    left, right = sorted((min_index, max_index))
    positive = sum(1 for item in values[left + 1:right] if item > 0)
    print(f"Индекс первого минимума: {min_index}")
    print(f"Индекс первого максимума: {max_index}")
    print(f"Положительных между ними: {positive}")
