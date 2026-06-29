import math
def checkvar(n):
    if n<2: return False
    else:
        for i in range(2, int(math.sqrt(n))+1):
            if n%i==0: return False
        return True
n = int(input())
g=0
for i in range(2, n+1):
    k = checkvar(i)
    if k == True:
        g = g + i
if checkvar (g) == True:
    print("YES")
else:
    print("NO")
