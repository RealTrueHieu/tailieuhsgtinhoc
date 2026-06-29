fi = open("COVUA.INP", "r")
fo = open("COVUA.OUT", "w")
n = int(fi.readline())
fi.close()
for i in range(1, n+1):
    for j in range(1, n+1):
        if i%2!=0:
            if j%2!=0:
                fo.write("W")
            else:
                fo.write("B")
        else:
            if j%2!=0:
                fo.write("B")
            else:
                fo.write("W")
    fo.write("\n")
fo.close()