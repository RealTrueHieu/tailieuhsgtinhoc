a, b, c, d = map(int,input().split())
max = 0
min =10**9
if a>max:
    max = a
if b>max:
    max = b
if c>max:
    max = c
if d>max:
    max = d
if a<min:
    min = a
if b<min:
    min = b
if c<min:
    min = c
if d<min:
    min = d
print(min, end = " ")
print(max)
