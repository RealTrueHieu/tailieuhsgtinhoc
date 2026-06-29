fo = open("UCLN.INP", "r")
fe = open("UCLN.OUT", "w")
a,b = map(int,fo.readline().split())
fo.close()
while b>0:
    (a,b)=(b, a%b)
fe.write(str(a))
fe.close()
