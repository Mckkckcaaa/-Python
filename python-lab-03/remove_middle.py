if __name__ == "__main__":
    word = input()
    if not word:
        raise SystemExit("Ошибка: слово не должно быть пустым")
    middle = len(word) // 2
    left_end = middle if len(word) % 2 else middle - 1
    result = word[:left_end] + word[middle + 1:]
    print(f"Результат: {result}")
