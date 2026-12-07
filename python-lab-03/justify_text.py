if __name__ == "__main__":
    text = input()
    target_length = int(input())
    if text.startswith(" ") or text.endswith(" ") or any(
        char.isspace() and char != " " for char in text
    ):
        raise SystemExit("Ошибка: допустимы только пробелы между словами")
    words = text.split()
    if len(words) < 2:
        raise SystemExit("Ошибка: нужно не менее двух слов")
    if not len(text) <= target_length <= 10_000:
        raise SystemExit("Ошибка: недопустимая длина")
    gaps = len(words) - 1
    letters = sum(map(len, words))
    base, extra = divmod(target_length - letters, gaps)
    parts = [words[0]]
    for index, word in enumerate(words[1:]):
        width = base + (index < extra)
        parts.append(" " * width)
        parts.append(word)
    print("".join(parts))
