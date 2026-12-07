from math import sqrt

a = float(input())
b = float(input())

abs_a = abs(a)
abs_b = abs(b)
arithmetic_mean = (abs_a + abs_b) / 2
geometric_mean = sqrt(abs_a * abs_b)

print(f"{arithmetic_mean:.2f}")
print(f"{geometric_mean:.2f}")
