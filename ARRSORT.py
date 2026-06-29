n =int(input())
a = list(map(float, input().split()))
tangdan = sorted(a)
giamdan = sorted(a, reverse = True)
print(*tangdan) #bỏ ngoặc vuông phải có * của mảng VD *a
print(*giamdan)