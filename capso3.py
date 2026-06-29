def checksnt(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

n = int(input())
a = list(map(int, input().split()))
d = 0
for i in range(0, n - 1):
    for j in range(i + 1, n):
        k = a[i] + a[j]
        if checksnt(k) == True:
            d = d + 1
print(d)