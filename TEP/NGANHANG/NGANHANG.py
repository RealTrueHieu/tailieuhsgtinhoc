import sys
fi = open("NGANHANG.INP", "r")
a, b = map(int, fi.readline().split())
fi.close()
stdoutchuan = sys.stdout
with open("NGANHANG.OUT","w") as fo:
    sys.stdout = fo
    g = 0
    while a < b:
        a = a + (a//10)
        g = g + 1
    print(g)
    sys.stdout = stdoutchuan
