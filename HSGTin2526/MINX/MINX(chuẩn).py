import math
T = int(input())
for _ in range(T):
    a,b,c = map(int, input().split())
    m1 = b//math.gcd(a,b)
    m2 = c//math.gcd(b,c)
    m3 = a//math.gcd(a,c)
    f = math.lcm(math.lcm(m1,m2),m3)
    print(f)