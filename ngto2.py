import math
def xdsnt(n):
    if n<2:
        return False
    else:
        for i in range (2,int(math.sqrt(n))+1):#lỗi thiếu  +1 :))))
            if n%i==0:
                return False
        return True
def tach(p):
    e = 0
    while p>0:
        r = p%10
        p= p//10
        e=e+r
    return e
m = int(input())
h = tach(m)
z = xdsnt(h)
if z == True:
    print("YES")
else:
    print("NO")