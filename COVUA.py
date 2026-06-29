#cách 1:
n = int(input())
for i in range (n):
    if i%2!=0:
        for j in range (n):
            if j %2!=0:
                print("W", end="")
            else:
                print("B", end="")
    if i%2==0:
        for j in range (n):
            if j%2!=0:
                print("B", end="")
            else:
                print("W", end="")
    print()
#cách 2(duyệt ít hơn):
n = int(input())
for i in range(1,n+1):
    for j in range(1, n+1):
        if i%2 != 0:
            if j % 2 != 0:
                print("W", end="")
            else:
                print("B",end="")
        else:
            if j % 2 != 0:
                print("B", end="")
            else:
                print("W", end="")
    print()