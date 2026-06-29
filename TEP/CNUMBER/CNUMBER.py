import sys
def sodep(n):
    d = 0
    g = 0
    while n>0:
        r = n%10
        n= n//10
        g = g+1
        if r ==6 or r ==8:
            d = d+1
    if d == g:
        return True
    else:
        return False
fo = open("CNUMBER.INP", "r")
n = int(fo.readline())
std = sys.stdout
with open("CNUMBER.OUT", "w") as fi:
    sys.stdout = fi
    a = []
    d = 0
    for i in range(1, n+1):
        k = sodep(i)
        if k == True:
            a.append(i)
    print(len(a))
    std = sys.stdout
