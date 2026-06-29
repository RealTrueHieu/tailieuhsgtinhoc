n = int(input())
d = 1
t = 0
while n>9:
    a = n%10
    m = n//10
    n = m
    d = d+1
    t = t+a
t=t+n
print(d)
print(t)