
#Data: 23, 89, 12, 45, 67, 31, 56, 90, 11, 78, 44, 29, 62, 15, 83, 54, 37, 92, 08, 71, 19, 42, 63, 85, 30, 3, 4, 5, 6, 7, 8, 9

chuoi = input("Nhập các số: ")
danhsach = [float(x) for x in chuoi.split()]
lon_nhat = danhsach[0]
nho_nhat = danhsach[0]
for so in danhsach:
    if so > lon_nhat:
        lon_nhat = so
    if so < nho_nhat:
        nho_nhat = so
print(f"Giá trị lớn nhất: {lon_nhat}")
print(f"Giá trị nhỏ nhất: {nho_nhat}")