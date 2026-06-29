#cách 1
n, x = map(int, input().split())
a = list(map(int, input().split()))
dem = 0
for i in range(0, n-1):
    for j in range(i+1, n):
        if a[i]+a[j]==x:
            dem +=1
print(dem)
#cách 2
n, x = map(int, input().split())
a = list(map(int, input().split()))
dem = 0
for i in range(0, n-1):
    if a[i]+a[i+1]==x:
        dem = dem+1
print(dem)