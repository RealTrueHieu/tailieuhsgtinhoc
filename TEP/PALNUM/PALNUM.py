import sys
def tach(n):
    t = n
    a1 = 0
    while t>0:
        r = t%10
        t = t//10
        a1 = a1*10+r
    return a1
def checkvar(n):
    if n == tach(n):
        return True
    else:
        return False
fi = open("PALNUM.INP","r")
n = int(fi.readline())
std = sys.stdout
with open("PALNUM.OUT", "w") as fo:
    sys.stdout = fo
    a = n
    a1=0
    while a>0:
        r = a%10
        a = a//10
        a1 = a1*10+r
    if a1 == n: print(n)
    else:
        while True:
            d = tach(n)
            n = n + d
            if checkvar(n)==True:
                print(n)
    sys.stdout = std

