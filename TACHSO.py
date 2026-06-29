n = input()
h =[]
for i in n:
    if i.isdigit()==True:
        h.append(i)
print(*h)