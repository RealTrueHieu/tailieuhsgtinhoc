import math
def checksnt(n):
    if n<2:
        return False
    else:
        for i in range (2, int(math.sqrt(n))+1):
            if n%i==0:
                return False
        return True
def tong(n):
    a1=0
    while n>0:
        r = n%10
        n = n//10
        a1 = a1+r
    return a1
n = int(input())
a = list(map(int,input().split()))
l = 0
arr=[]
for i in range (len(a)):
    h = a[i]
    if (checksnt(h)==True):
        k = tong(h)
        if checksnt(k):
            l = l+1
            arr.append(h)
print(l)
print(*arr)