import sys
of = open("TAMGIAC.INP", "r")
n = int(of.readline())
of.close()
with open("TAMGIAC.OUT", "w") as ow:
    sys.stdout = ow
    for i in range(0,n+1):
        for j in range(n-i):
            print("*", end ='')
        print()
sys.stdout = sys.__stdout__
