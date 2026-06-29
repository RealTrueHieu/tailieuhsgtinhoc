def SoDep(x):
    q=0
    f=0
    while x>0:
        r = x%10
        x = x//10
        q = q+1
        if r == 8 or r==6:
            f =f +1
    if q == f:
        return True
    else:
        return False
    return False
n =int(input())
a = list(map(int, input().split()))
t1faker=0
for i in range(n):
    u = SoDep(a[i])
    if u == True:
        t1faker=t1faker+1
print(t1faker)
