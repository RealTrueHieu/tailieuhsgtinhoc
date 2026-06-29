#Đáp án chỉ nhận được 80% số điểm,nhưng ko TLE
import sys
def TCS(x):
    a1=0
    while (x>0):
        r = x%10
        x = x//10
        a1 = a1+r
    return a1
fo = open("SONGUON.INP", "r")
m =  int(fo.readline())
fo.close()
std = sys.stdout
with open("SONGUON.OUT", "w") as fi:
    sys.stdout = fi
    for i in range (1, 200+1):
        n = m-i
        if n>0 and TCS(n)==i:
            print(n)
            break
    else:
        print("-1")
    std = sys.stdout