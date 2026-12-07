if __name__ == "__main__":
    text = input()
    first_n = text.index("н")
    first_k = text.index("к")
    if first_n < first_k:
        print("Раньше н")
    else:
        print("Раньше к")
