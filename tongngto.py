import math
def checkvar (n):
    d = 0
    if n<2:
        return False
    else:
        for i in range(2, int(math.sqrt(n))+1):
            if n%i ==0:
                return False
        return True
x = int(input())
d = 0
for i in range (1, x+1):
    r = checkvar(i)
    if r == True:
        d = d+i
    else:
        d = d
print(d)

