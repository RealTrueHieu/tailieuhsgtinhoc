import sys
def checksnt(n):
    if n < 2:
        return False
    else:
        for i in range(2, int(n**0.5)+1):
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
fo = open("NGTO2.INP", "r")
a =int(fo.readline())
fo.close()
std = sys.stdout
with open("NGTO2.OUT", "w") as fi:
    sys.stdout = fi
    k = tach(a)
    h = checksnt(k)
    if checksnt == True:
        print("YES")
    else:
        print("NO")
    sys.stdout = std