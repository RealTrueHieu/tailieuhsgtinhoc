import math
n = int(input())
d = 0
a = []
for i in range(1, n + 1):
    g = int(math.sqrt(i))
    if g * g == i:
        a.append(i)
        d = d + 1
print(d)
print(*a)