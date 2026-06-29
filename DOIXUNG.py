n = int(input())
a=n
a1=0
while a>0:
    r = a%10
    a = a//10
    a1 = a1*10+r
if a1==n:
    print("YES")
else:
    print("NO")