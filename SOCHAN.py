n = int(input())
d = 0
a = []
for i in range(1, n + 1):
    if i % 2 == 0:
        a.append(i)
        d += 1
print(d)
print(*a)
