i = int(input())
v = 0
n = 0
if i%2==0:
    v = v + (i//2)
    n = n +(i//2)
else:
    v = v +i//2
    n = n +i//2+1
print(v, n)