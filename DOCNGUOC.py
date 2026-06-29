def reverse_num(n):
    rev = 0
    while n>0:
        rev = rev*10+n%10
        n //= 10
    return rev
a, b = map(int, input() .split())
c= reverse_num(a)
d= reverse_num(b)
if c>d:
    print (c)
elif d>c:
    print (d)
else:
    print ("bằng nhau")