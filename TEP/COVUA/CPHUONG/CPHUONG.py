import math
import sys
fo = open("CPHUONG.INP", "r")
n = int(fo.readline())
idk = sys.stdout
with open("CPHUONG.OUT","w") as fe:
    sys.stdout = fe
    d = 0
    a = []
    for i in range(1, n+1):
        g = int(math.sqrt(i))
        if g*g == i:
            a.append(i)
            d = d +1
    print(d)
    print(*a)
    sys.stdout = idk
