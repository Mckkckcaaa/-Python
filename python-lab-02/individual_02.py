if __name__ == "__main__":
    x = int(input())
    y = int(input())
    if x <= 0 or y <= 0:
        raise SystemExit("Ошибка: нужны натуральные числа")
    if x % y == 0:
        print("Делится")
    else:
        print("Не делится")
