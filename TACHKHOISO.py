n = input()
h =[]
f = ""
for i in n:
    if i.isdigit()==True:
        f = f+i
    else:
        if f!="":
            h.append(f)
            f= ""
if f!="":
    h.append(f)
print(*h)

