import math
n = int(input())
if n==1:
    print("0")
else:
    s=1
    for i in range (2,int(math.sqrt(n))+1):
        if n%i==0:
            j = n//i
            if i != j:
                s = s+i +n//i
            elif i == j:
                s = s + i
if s>n:
    print("1")
else:
    print("0")
#dùng thử cách này xem
def uoc(n):
    s = 1
    for i in range(2, int(n**0.5)+1):
        if n%i==0:
            j = n//i
            if i!=j:
                s = s+i+j
            elif i ==j:
                s = s+i
    return s
a = int(input())
k  =uoc(a)
if k>a:
    print("1")
else:
    print("0")