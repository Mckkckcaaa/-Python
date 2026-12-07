from operator import itemgetter

if __name__ == "__main__":
    count = int(input())
    if count <= 0:
        raise SystemExit("Ошибка: количество должно быть положительным")

    readings = []
    for _ in range(count):
        name = input().strip()
        temperature = float(input())
        readings.append((name, temperature))

    average = sum(temperature for _, temperature in readings) / count
    above = [(name, temperature) for name, temperature in readings if temperature > average]
    above.sort(key=itemgetter(1), reverse=True)

    print(f"Средняя температура: {average:.2f}")
    if above:
        for name, temperature in above:
            print(f"{name}: {temperature:.2f}")
    else:
        print("Измерений выше среднего нет")
