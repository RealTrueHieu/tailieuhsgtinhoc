import math
def GCD(x,y):
    while y!=0:
        (x,y) = (y, x%y)
    return x;
a,b = map(int, input().split())
d = 0
x = a*b//GCD(a,b)
y = a*b//x
for i in range(1, a*b):
    bc = x*i
    print(bc, end=" ")
    d = d+1
    if d==y:
        break
