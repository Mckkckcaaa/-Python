n = int(input("Введите пятизначное число n: "))
left = n // 1000
right = n % 100
result = left * 100 + right
print(f"Число без средней цифры: {result}")
