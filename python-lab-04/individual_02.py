if __name__ == "__main__":
    original = list(map(float, input().split()))
    if not original:
        raise SystemExit("Ошибка: список пуст")

    zero_count = original.count(0.0)
    first_minimum = original.index(min(original))
    after_minimum = sum(original[first_minimum + 1:], 0.0)

    ordered = original.copy()
    ordered.sort(key=abs)
    print(f"Количество нулей: {zero_count}")
    print(f"Сумма после первого минимума: {after_minimum:g}")
    print(f"Исходный список: {original}")
    print(f"Итоговый список: {ordered}")
