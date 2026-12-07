if __name__ == "__main__":
    grades = tuple(map(int, input().split()))
    if any(grade not in (2, 3, 4, 5) for grade in grades):
        raise SystemExit("Ошибка: оценки должны быть от 2 до 5")

    frequencies = tuple(grades.count(grade) for grade in (2, 3, 4, 5))
    twos, threes, fours, fives = frequencies
    print(f"Двоек: {twos}; троек: {threes}; четвёрок: {fours}; пятёрок: {fives}")
