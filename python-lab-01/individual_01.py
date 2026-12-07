price_candy = float(input("Введите цену за кг конфет: "))
price_cookies = float(input("Введите цену за кг печенья: "))
price_apples = float(input("Введите цену за кг яблок: "))
x = float(input("Введите массу конфет x: "))
y = float(input("Введите массу печенья y: "))
z = float(input("Введите массу яблок z: "))
total = price_candy * x + price_cookies * y + price_apples * z
print(f"Общая стоимость: {total:.2f}")
