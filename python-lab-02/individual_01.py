from decimal import Decimal

if __name__ == "__main__":
    mass = Decimal(input())
    if not mass.is_finite() or not 0 <= mass <= 1000:
        raise SystemExit("Ошибка: масса вне [0, 1000]")
    if mass <= 50:
        payment = mass * Decimal("0.30")
    elif mass <= 75:
        payment = mass * Decimal("0.50")
    elif mass <= 90:
        payment = mass * Decimal("0.65")
    else:
        payment = mass * Decimal("0.70") + 20
    print(f"Оплата: {payment:.2f} руб.")
