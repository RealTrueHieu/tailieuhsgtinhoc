import math

a = float(input())
R = a / math.sqrt(3)
S_circle = math.pi * R * R
S_triangle = (a**2 * math.sqrt(3)) / 4
S = S_circle - S_triangle
print(f"{S:.2f}")
