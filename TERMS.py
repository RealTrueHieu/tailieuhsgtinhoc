import math
n = int(input())
lower_bound = math.ceil((n - 1) / 2)
c1 = n - lower_bound + 1
c2 = n * n - n
print(c1, c2)
