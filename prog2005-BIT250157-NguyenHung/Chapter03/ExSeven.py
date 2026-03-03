#Data: 34 98 9 88 883 33

nhom = input("Nhập các số: ")
danhsach = [float(x) for x in nhom.split()]
so_can_tim = float(input("Nhập số cần tìm: "))
vi_tri = -1
for i in range(len(danhsach)):
    if danhsach[i] == so_can_tim:
        vi_tri = i
        break
if vi_tri != -1:
    print(f"Tìm thấy số tại vị trí thứ: {vi_tri}")
else:
    print("Không tìm thấy số")