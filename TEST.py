import math;
n = int(input())
d=0 #biến đếm ước
if n <2: #1 số nguyên tố ngoài việc phải chia hết cho 1 và chính nó thì cũng phải lớn hơn hoặc = 2
    print("NO")
else:
    for i in range (2, int(math.sqrt(n))+1):
        if n%i==0:#nếu số n chia cho số lần lặp (từ 2 đến n mà phát hiện ra 1 số chia hết cho i)
            d=d+1#cộng thêm d+1 vào
            print("NO")#ko phải số nguyên tố nên NO ngay lập tức
            break #hủy vòng lặp tránh TLE
    if d ==0:
        print("YES")