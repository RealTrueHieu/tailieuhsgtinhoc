import math
import sys
fi = open("MINX.INP", "r")
T = int(fi.readline())
std = sys.stdout
with open("MINX.OUT", "w") as fo:
    sys.stdout = fo
    for _ in range(T):
        a,b,c = map(int, fi.readline().split())
        m1 = b//math.gcd(a,b)
        m2 = c//math.gcd(b,c)
        m3 = a//math.gcd(a,c)
        f = math.lcm(math.lcm(m1,m2),m3)
        print(f)
    fi.close()
    fo.close()
    sys.stdout = std