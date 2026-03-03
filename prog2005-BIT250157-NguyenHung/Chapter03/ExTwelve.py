# data 1 2 3    3 3 3 
#       4 5 6   4 5 6
#       7 8 9   4 2 4

m = int(input("Nhập số hàng m: "))
n = int(input("Nhập số cột n: "))
print("Nhập ma trận thứ nhất:")
ma_tran_1 = []
for i in range(m):
    hang = [float(x) for x in input(f"Nhập hàng {i+1} : ").split()]
    ma_tran_1.append(hang)
print("Nhập ma trận thứ hai:")
ma_tran_2 = []
for i in range(m):
    hang = [float(x) for x in input(f"Nhập hàng {i+1}: ").split()]
    ma_tran_2.append(hang)
ma_tran_ket_qua = []
for i in range(m):
    hang_moi = []
    for j in range(n):
        hang_moi.append(ma_tran_1[i][j] + ma_tran_2[i][j])
    ma_tran_ket_qua.append(hang_moi)
print("Ma trận kết quả sau khi cộng:")
for hang in ma_tran_ket_qua:
    print(" ".join(str(x) for x in hang))