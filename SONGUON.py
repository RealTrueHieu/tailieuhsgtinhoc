#Đáp án chỉ nhận được 80% số điểm,nhưng ko TLE
def TCS(x):
    a1=0
    while (x>0):
        r = x%10
        x = x//10
        a1 = a1+r
    return a1
m =  int(input())
max =  10**18
for i in range (1, 200+1):
    n = m-i
    if n>0 and TCS(n)==i:
        if n <max:
            max = n
if max<10**9:
        print(max)
else:
    print("-1")