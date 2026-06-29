n, f = input().split()
n = int(n)
f = float(f)
a = list(map(float, input().split()))

for i in range(len(a)):
    if a[i]<0:
        print(a[i], end = " ")
        break
for i in range(n-1, -1, -1):
    if a[i]>0:
        print(a[i])
        break
for i in range(len(a)):
    if a[i]==f:
        print(i+1, end = " ")
        break
for i in range(n-1, -1, -1):
    if a[i] == f:
        print(i+1)
        break