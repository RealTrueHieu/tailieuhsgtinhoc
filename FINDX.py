z = input()
s = input()
d = 0
g = []
for i in range(len(s)):
    if s[i] == z:
        d = d+1
        g.append(i)

print(d)
print(*g, end=" ")
