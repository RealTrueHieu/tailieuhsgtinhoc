def UCLN(a,b):
    while b>0:
        a,b = b,a%b
    return a
def BCNN(a,b):
    return a*b//UCLN(a,b)
fo = open("BOICHUNG.INP", "r")
a,b = map(int, fo.readline().split())
fo.close
std = sys.stdout
with open("BOICHUNG.OUT", "w") as fi:
    std.sysout = fi
    arr = []
    a = abs(a)
    b = abs(b)
    slbc = a*b//BCNN(a,b)
    for i in range(1, slbc+1):
        c = BCNN(a,b)*i
        arr.append(c)
    print(*arr)
    sys.stdout = std