def GCD(x,y):
    while y!=0:
        (x,y) = (y, x%y)
    return x;
x,y,z = map(int, input() .split())
x = abs(x)
y = abs(y)
z = abs(z)
c = GCD(x,y)
d = GCD(c,z)
print (d)