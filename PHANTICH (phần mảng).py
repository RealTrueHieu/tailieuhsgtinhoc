n = int(input())
p = 2
a = []
while p*p <= n:
    if n%p==0:
        n = n/p
        a.append(p)
    else:
        p = p+1
if n>1:
    n = int(n)
    a.append(n)
    for i in range(len(a)):
        d = 0
        t = 0
        for h in range(i, len(a)):
            if a[h] == a[i]:
                d = d+1
        if d == 1:
            for j in range(len(a)):
                if a[j] == a[i]:
                    t =t+1
            print(a[i], t)