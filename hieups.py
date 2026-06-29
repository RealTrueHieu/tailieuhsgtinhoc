def GCD(a, b):
    a = abs(a)
    b = abs(b)
    while b > 0:
        (a, b) = (b, a % b)
    return a
a, b = map(int, input().split())
c, d = map(int, input().split())
if b == 0 or d == 0:
    print("Invalid")
else:
    LCM = b * d // GCD(b, d)
    k = LCM // b
    h = LCM // d
    ts1 = a * k
    ts2 = c * h
    v = ts1 - ts2
    p = LCM
    r = GCD(v, p)
    tu_so = v // r
    mau_so = p // r
    if mau_so < 0:
        tu_so = -tu_so
        mau_so = -mau_so
    if mau_so == 1:
        print(tu_so)
    elif tu_so == 0:
        print("0")
    else:
        print(f"{tu_so}/{mau_so}")