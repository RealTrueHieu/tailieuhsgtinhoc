import sys
fo = open("SOCHAN.INP", "r")
n = int(fo.readline())
fo.close
standard = sys.stdout
with open("SOCHAN.OUT", "w") as fe:
    sys.stdout = fe
    d = 0
    a = []
    for i in range(1, n+1):
        if i%2==0 and i%3==0:
            a.append(i)
            d = d+1
    print(d)
    print(*a)
    sys.stdout = standard