n = int(input())
a = n
x = 0
q = 0
while a>0:
    r = a%10
    a = a//10
    q = q+1
    if r==8 or r==6:
        x=x+1
if q == x:
    print("YES")
else:
    print("NO")