h = input()
g = input()
for i in range(len(g)):
    if g[i]==h:
        f = g.replace(h,'')
print(f)
