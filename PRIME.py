import math
def checksnt(x):
    if x<2:
        return False
    else:
        for i in range (2, int(math.sqrt(x))+1):
            if x%i==0:
                return False
        return True
n =int(input())
a = list(map(int, input().split()))
count = 0
sum = 0
for i in range(n):
    k = checksnt(a[i])
    if k == True:
        count = count+1
        sum = sum+a[i]
print(count, sum)

