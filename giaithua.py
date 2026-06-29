n = int(input())
r = 1 #Đặt r là biến lưu trữ với r = 1 vì trong phép lũy thừa thì số đầu tiên luôn là 1
for i in range (n,0,-1):
    r=r*i #Cho đếm từng số từ 1 đến n rồi nhân nó với r
print(f"{r}") #In kết quả cuối dùng f-string cho tiện