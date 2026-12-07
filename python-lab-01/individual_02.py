n = int(input())

first, last = divmod(n, 1000)
first_sum = first // 100 + first // 10 % 10 + first % 10
last_sum = last // 100 + last // 10 % 10 + last % 10
difference = abs(first_sum - last_sum)

print(difference)
