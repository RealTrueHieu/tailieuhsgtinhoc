def tach(n):
    a1 = 0
    while n>0:
        r = n%10
        n = n//10
        a1 = a1+r
    return a1
fo = open("NENSO.INP", "r")
a = int(fo.readline())
fo.close()
std = sys.stdout
with open("NENSO.OUT","w") as fi:
    sys.stdout = fi
    k = tach(a)
    while k>=10:
        k = tach(k)
    print(k)
    sys.stdout = std




