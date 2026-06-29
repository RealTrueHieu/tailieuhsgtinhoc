def GCD(x,y):
    while y>0:
        (x,y)=(y, x%y)
    return x
a,b = map(int, input(). split())
a = abs(a)
b = abs(b)
x= GCD(a,b)
if int(b/x) == 1:
    print(int(a/x))
elif int(a/x) == 0:
    print(0)
else:
    print(int(a/x),"/",int(b/x))



