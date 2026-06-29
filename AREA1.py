#có hỏi chatgpt về công thức
import math

a = float(input())
S_triangle = (a**2 * math.sqrt(3)) / 4
r = (a * math.sqrt(3)) / 6
S_circle = math.pi * r * r
S = S_triangle - S_circle
print(f"{S:.2f}")
