n = int(input())
u = list(map(int, input().split()))
a = sorted(u)
if 1<=n and n<=10**5:
    for i in range(0,n):
        g = 0
        t = 0
        for h in range(i,n):
            if a[h]==a[i]:
                g = g+1
        if g == 1:
            for j in range(len(a)):
                if a[j]==a[i]:
                    t =t+1
            print(a[i],t)