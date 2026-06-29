n, x = map(int, input().split())
a = list(map(int, input().split()))
dem = 0
for j in range(0, n-1):
    for q in range(j+1,n):
        if a[j]+a[q]==x:
            dem +=1

print(dem)
