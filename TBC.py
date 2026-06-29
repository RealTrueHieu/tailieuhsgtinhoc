n = int(input())
a = list(map(float, input().split()))
k = 10**9
u = sum(a)
tbc = sum(a)/len(a)
for i in range(len(a)):
    kc = abs(tbc - a[i])
    if kc<k:
        k = kc
        y = a[i]
print(tbc, y)
#CÁCH 2
n = int(input())
a = list(map(float, input().split())
d = 0
max = 10**9
for i in range(len(a)):
    d = d+a[i]
for j in range(len(a)):
    r = d - a[j]
    if r<max:
    max = r
print(f"{d/len(a):.2f}")
print(f"{max:.2f}")