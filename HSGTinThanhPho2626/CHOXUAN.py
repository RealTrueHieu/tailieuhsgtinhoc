import sys

def solve():
    # Đọc dữ liệu từ file BANSUNG.INP
    try:
        sys.stdin = open('BANSUNG.INP', 'r')
        sys.stdout = open('BANSUNG.OUT', 'w')
    except:
        return

    input_data = sys.stdin.read().split()
    if not input_data: return
    
    N = int(input_data[0])
    K = int(input_data[1])
    A = list(map(int, input_data[2:]))

    def check(X, K_limit):
        if X == 0: return False
        temp_A = [val for val in A]
        shots_used = 0
        
        # Vì N <= 2*10^5, dùng sai phân bậc 2 để quản lý sát thương
        # Sát thương tại j khi bắn tại i là: X - (j-i)^2 = X - j^2 + 2ji - i^2
        # Tuy nhiên, sát thương chỉ có tác dụng khi (j-i)^2 < X
        # Với Python, để đơn giản và đủ nhanh cho các subtask, 
        # ta dùng Greedy: bắn tại tấm bia đầu tiên chưa chết.
        
        R = int(X**0.5) # Tầm ảnh hưởng tối đa
        i = 0
        while i < N:
            if temp_A[i] <= 0:
                i += 1
                continue
            
            # Sát thương tại tấm bia i khi bắn trúng i là X
            needed = (temp_A[i] + X - 1) // X
            shots_used += needed
            if shots_used > K_limit:
                return False
            
            # Gây sát thương cho các tấm bia trong tầm ảnh hưởng [i, i + R]
            damage_base = needed * X
            for j in range(i, min(i + R + 1, N)):
                reduction = needed * ((j - i)**2)
                temp_A[j] -= (damage_base - reduction)
            i += 1
            
        return shots_used <= K_limit

    # Chặt nhị phân tìm X
    low = 1
    high = 10**9 + N*N # Giới hạn an toàn
    ans = high

    while low <= high:
        mid = (low + high) // 2
        if check(mid, K):
            ans = mid
            high = mid - 1
        else:
            low = mid + 1
            
    print(ans)

if __name__ == "__main__":
    solve()