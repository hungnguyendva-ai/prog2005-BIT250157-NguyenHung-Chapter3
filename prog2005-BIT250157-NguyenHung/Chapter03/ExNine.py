#Data: 23, 89, 12, 45, 67, 31, 56, 90, 11, 78, 44, 29, 62, 15, 83, 54, 37, 92, 08, 71, 19, 42, 63, 85, 30, 3, 4, 5, 6, 7, 8, 9

nhom = input("Nhập các số:   ")
danhsach = [int(x) for x in nhom.split()]
print("Các số lẻ là:")
for so in danhsach:
    if so % 2 != 0:
        print(so)