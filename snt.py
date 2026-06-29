import math
n = int(input())
d = 0
if n <2:
    print("NO")
else:
    for i in range (2, int(math.sqrt(n))):
        if n%i==0:
            d = d+1
            break
    if d>0:
        print("N0")
    else:
        print("YES")