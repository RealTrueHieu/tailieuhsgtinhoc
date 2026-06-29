#cách 1
s = input()
for i in range(10):
    a = s.count(str(i))
    print(a,end=" ")
#cách 2
a = [0]*10
s = input()
for i in s:
    if i in "0123456789":
        a[int(i)] += 1
print(*a)