n = int(input())
x_best, y_best = 1, n
min_sum = x_best + y_best
i = 2
while i * i <= n:
    if n % i == 0:
        j = n // i
        if i + j < min_sum:
            min_sum = i + j
            x_best, y_best = i, j
    i += 1
print(x_best, y_best)
