import sys
def uoc(n):
    s = 1
    for i in range(2, int(n**0.5)+1):
        if n%i==0:
            j = n//i
            if i!=j:
                s = s+i+j
            elif i ==j:
                s = s+i
    return s
fo = open("SOPP.INP", "r")
a = int(fo.readline())
std = sys.stdout
with open("SOPP.OUT", "w") as fi:
    sys.stdout = fi
    k  =uoc(a)
    if k>a:
        print("1")
    else:
        print("0")
    sys.stdout = std