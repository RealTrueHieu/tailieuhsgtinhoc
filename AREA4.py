import math
a, b, c = map(float, input().split())
h = math.sqrt(c**2 - ((b - a) / 2)**2)
Sthang = (a + b) * h / 2
r = h / 4
Stron = 3.14 * r * r
S = Sthang - Stron
print(f"{S:.2f}")
