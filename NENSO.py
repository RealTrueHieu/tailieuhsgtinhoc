n = int(input())
a1=0
while n>0:
    r = n%10
    n =  n//10
    a1 = a1+r
while a1>9:
    r = a1%10
    a1 = a1//10
    a1 = a1+r
print(a1)

