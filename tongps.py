def GCD(a,b):
    a = abs(a)
    b = abs(b)
    while b>0:
        (a,b)=(b, a%b)
    return a
a,b = map(int, input().split())
c,d = map(int, input().split())
if b == 0 or d == 0:
    print("Invalid")
else:
    LCM = b*d//GCD(b,d)
    k = LCM // b
    h = LCM // d
    ts1 = a * k
    ms1 = b * k
    ts2 = c * h
    ms2 = d * h
    v = ts1+ts2
    p = ms1
    r = GCD(v,p)
    if  p//r == 1:
        print(v//r)
    elif v//r == 0:
        print("0")
    elif v != p:
        print(v//r,"/",p//r)
    else:
        print("1")




