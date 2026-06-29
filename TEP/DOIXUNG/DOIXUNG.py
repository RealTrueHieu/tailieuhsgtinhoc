import sys
def tach(n):
    a1 = 0
    while n > 0:
        r =  n%10
        n = n//10
        a1 = a1*10+r
    return a1
fo = open("DOIXUNG.INP", "r")
a = int(fo.readline())
std = sys.stdout
with open("DOIXUNG.OUT", "w") as fi:
    sys.stdout = fi
    n = a
    k = tach(n)
    if k==a:
        print("YES")
    else:
        print("NO")
    sys.stdout = std