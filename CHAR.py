s = input()
b = s.lower()
a = sorted(b)
n = len(a)
for i in range (n):
    if ('a'<=a[i]<="z"):
        m = 0
        for k in range(i):
            if (a[k]==a[i]):
                m = m+1
        if (m==0):
            t = a.count(a[i])
            print(a[i],t)