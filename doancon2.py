n = int(input())
a = list(map(int, input().split()))
max = 1
if n <=1:
    print(n)
else:
    for i in range(0, n-1):
        d= 1
        for j in range(i, n-1):
            if a[j]*a[j+1]<0:
                d = d+1
                if d>max: max =d
            else:
                break
print(max)
