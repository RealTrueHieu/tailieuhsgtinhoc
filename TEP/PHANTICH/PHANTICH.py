import sys
fo = open("PHANTICH.INP", "r")
n = int(fo.readline())
fo.close()
std = sys.stdout
with open("PHANTICH.OUT", "w") as fi:
    sys.stdout = fi
    a = []
    max = 1000000000
    s = 1+n
    s1 = 0
    if s < max:
        max = s
    for i in range(2, int(n**0.5)+1):
        if n%i==0:
            j = n//i
            s1 = i +j
            if s1<max:
                max = s1
                a.append(i)
                a.append(j)
    print(*a)
    sys.stdout = std 