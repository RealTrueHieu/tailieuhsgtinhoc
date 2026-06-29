import math
import sys
def checksnt(n):
    for i in range(2, int(math.sqrt(n))+1):
        if n%i==0:
            return False
    return True
def tach(n):
    a1 = 0
    while n>0:
        r = n%10
        n = n//10
        a1 = a1+r
    return a1
fi = open("DPRIME.INP", "r")
n = int(fi.readline())
a = list(map(int, fi.readline().split()))
fi.close()
std = sys.stdout
with open("DPRIME.OUT", "w") as fo:
    sys.stdout = fo
    arr = []
    f = 0
    for i in range(len(a)):
        k = checksnt(a[i])
        if k == True:
            h = tach(a[i])
            g = checksnt(h)
            if g == True:
                arr.append(a[i])
                f = f+1
    print(f)
    print(*arr)
    sys.stdout = std