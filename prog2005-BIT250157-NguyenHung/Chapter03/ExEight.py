#Data: 23, 89, 12, 45, 67, 31, 56, 90, 11, 78, 44, 29, 62, 15, 83, 54, 37, 92, 08, 71, 19, 42, 63, 85, 30, 3, 4, 5, 6, 7, 8, 9



nhomm = input("Nhập các số: ")
danhsach = [float(x) for x in nhomm.split()]
tim_thay = False
for so in danhsach:
    if so > 10:
        print(f"Số đầu tiên lớn hơn 10: {so}")
        tim_thay = True
        break
if not tim_thay:
    print("Không có số nào lớn hơn 10")