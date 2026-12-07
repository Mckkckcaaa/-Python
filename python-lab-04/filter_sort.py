if __name__ == "__main__":
    original = list(map(int, input().split()))
    filtered = [value for value in original if value >= 0]
    ordered = sorted(filtered, reverse=True)

    print(f"Исходный список: {original}")
    print(f"После фильтрации: {filtered}")
    print(f"После сортировки: {ordered}")
