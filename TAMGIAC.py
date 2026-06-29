n = int(input())
# Vòng lặp i lo việc tạo ra n dòng
for i in range(n):
    # Vòng lặp j lo việc in i dấu * trên 1 dòng
    for j in range(0, n-i):
        print("*", end="")
    # Hết vòng lặp j, ta xuống dòng
    print()