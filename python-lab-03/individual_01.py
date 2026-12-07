if __name__ == "__main__":
    text = input()
    for position, letter in enumerate(text, start=1):
        if position % 2 == 0 and letter == "и":
            print(letter)
