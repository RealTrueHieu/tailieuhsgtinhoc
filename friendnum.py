import math
def TONGUOC(n):
    s = 1
    for i in range(2,int(math.sqrt(n))+1):
        j = n//i
        if n%i == 0:
            if i != j:
                s = s+i+j
            elif i == j:
                s = s+i
    return s
a, b = map(int, input().split())
h = TONGUOC(a)
k = TONGUOC(b)
if h ==b and k == a:
    print("YES")
else:
    print("NO")
