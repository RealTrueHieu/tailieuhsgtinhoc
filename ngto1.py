import math
def checksnt(n):
    if n<2:
        return False
    else:
        for i in range (2, int(math.sqrt(n))+1):
            if n%i==0:
                return False
        return True
n = int(input())
k = 0
for i in range (1, int(math.sqrt(n))+1):
    if n%i==0:
        j = n//i
        if (i==n//i):
            k = k+1
        else:
            k=k+2
h = checksnt(k)
if h == True:
    print("YES")
else:
    print("NO")