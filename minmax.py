a = int(input())
n = list(map(float, input().split()))
x = max(n)
y = min(n)
print(x,y)
#cách 2:
n = int(input())
a = list(map(float, input().split()))
min = 10**9
max = 0
for i in range(len(a)):
    if a[i]<min:
        min=a[i]
    if a[i]>max:
        max = a[i]
print(f"{max:.2f} {min:.2f}")