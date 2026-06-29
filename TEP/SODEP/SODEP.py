def tach(n):
    a1 = 0
    q = 0
    d = 0
    while n>0:
        q = q+1
        r = n%10
        n = n//10
        if r == 6 or r == 8:
            d = d+1
    if d == q:
        return True
    else:
        return False
fo = open("SODEP.INP", "r")
a = int(fo.readline())
std = sys.stdout
with open("SODEP.OUT", "w") as fi:
    sys.stdout = fi
    d = tach(a)
    if d == True:
        print("YES")
    else:
        print("NO")
    std = sys.stdout
