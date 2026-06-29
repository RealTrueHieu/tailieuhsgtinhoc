n = int(input())
a = list(map(int, input().split()))
max = 0
for i in range (len(a)):
    t = 0
    for j in range(i, n-1):
        t = t+a[j]
        if t>max:
            max = t
print(max)
#cách 2 :))))))
n = int(input())
a = list(map(int, input().split()))
max= 0
for i in range(0, n-1):
    s = a[i]
    for j in range(i+1, n):
        s = s + a[j]
        if s>max:
            max = s
print(max)