n =int(input())
x =float(input())
a = list(map(float, input().split()))
for i in range(len(a)):
    if a[i]<0:
        print(f"{a[i]:.2f}",end=" ")
        break
else:
    print("NULL", end = " ")
for i in range(n-1,-1,-1):
    if a[i]>0:
        print(f"{a[i]:.2f}")
        break
else:
    print("NULL")
for i in range(n):
    if a[i]==x:
        print(i+1,end=" ")
        break


for i in range(n-1,-1,-1):
    if a[i]==x:
        print(i+1)
        break
else:
    print("NULL", end=" ")