if __name__ == "__main__":
    month = int(input())
    if month == 12 or 1 <= month <= 2:
        season = "Зима"
    elif 3 <= month <= 5:
        season = "Весна"
    elif 6 <= month <= 8:
        season = "Лето"
    elif 9 <= month <= 11:
        season = "Осень"
    else:
        season = "Ошибка: номер месяца"
    print(season)
