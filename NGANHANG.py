n,m = map(int, input() .split())
d = 0
while (n<m):
    n = n+(n/10)
    d = d+1
print (d)