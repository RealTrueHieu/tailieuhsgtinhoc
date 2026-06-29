import sys
def daonguoc(n):
    a1 = 0
    while n>0:
        r = n%10
        n = n//10
        a1 = a1*10+r
    return a1
fo = open("DOCNGUOC.INP", "r")
a,b = map(int, fo.readline().split())
fo.close()
outchuan = sys.stdout
with open("DOCNGUOC.OUT", "w") as fi:
    sys.stdout = fi
    d = daonguoc(a)
    e = daonguoc(b)
    if d>e:
        print(d)
    elif d<e:
        print(e)
    else:
        print("EQUAL")
    sys.stdout = outchuan