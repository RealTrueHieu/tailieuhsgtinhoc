n = input()
k = []
for i in n:
    if i.isdigit() == True:
        k.append(i)
if k!='':
    num = int(''.join(k))
d = 0
while num>0:
    r = num%10
    num=num//10
    d = d+r
print(d)


