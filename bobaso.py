n = int(input())
arr = list(map(int, input().split()))
a= sorted(arr)
dem = 0
max = 0
for i in range(1,n-2):
    for j in range (i+1, n-1):
        for k in range(j+1,n):
            if a[i]+a[j]>a[k]:
                dem = dem+1
                tong = a[i]+a[j]+a[k]
            if tong >max:
                max = tong
print(dem, max)